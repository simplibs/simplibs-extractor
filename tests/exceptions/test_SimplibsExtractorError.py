import ast
import importlib
import re
from pathlib import Path

import pytest
import simplibs.exception

PACKAGE_NAME = "extractor"  # the part after `simplibs.`

# `extractor_python` -> SimplibsExtractorPythonError
MARKER = "Simplibs" + "".join(part.capitalize() for part in PACKAGE_NAME.split("_")) + "Error"

PACKAGE_DIR = Path(importlib.import_module(f"simplibs.{PACKAGE_NAME}").__file__).parent

# The names that validate on behalf of the library and take `exception=`
VALIDATORS = {"validate_call", "validate_dataclass", "to_action", "create_action"}

# Files left without the mark on purpose, relative to the package, each with a comment that says why
UNMARKED: set[str] = set()

# The error classes of `simplibs-exception`; a warning is not an error and needs no mark
ERROR_CLASSES = {
    name
    for name, value in vars(simplibs.exception).items()
    if isinstance(value, type) and issubclass(value, BaseException) and not issubclass(value, Warning)
}


def _parse(path: Path) -> ast.Module:
    return ast.parse(path.read_text(encoding="utf-8"))


def _name(node: ast.AST) -> str | None:
    return getattr(node, "id", getattr(node, "attr", None))


def _is_card(node: ast.AST) -> bool:
    # A call of an error class of `simplibs-exception`, or any call that names its error (a class of the library's own)
    if not isinstance(node, ast.Call):
        return False
    called = _name(node.func)
    return called in ERROR_CLASSES or any(keyword.arg == "error_name" for keyword in node.keywords)


def _sources(package_dir: Path) -> list[Path]:
    return [
        path
        for path in sorted(package_dir.rglob("*.py"))
        if path.relative_to(package_dir).parts[0] not in {"exceptions", "_old"}
    ]


def _cards(package_dir: Path) -> list[tuple[Path, ast.Call]]:
    return [(path, node) for path in _sources(package_dir) for node in ast.walk(_parse(path)) if _is_card(node)]


def _validators(package_dir: Path) -> list[tuple[Path, ast.expr]]:
    # A bare decorator (`@validate_call`), a decorator with options and a call of `create_action`
    found = []
    for path in _sources(package_dir):
        if path.relative_to(package_dir).as_posix() in UNMARKED:
            continue
        for node in ast.walk(_parse(path)):
            for decorator in getattr(node, "decorator_list", []):
                if not isinstance(decorator, ast.Call) and _name(decorator) in VALIDATORS:
                    found.append((path, decorator))
            if isinstance(node, ast.Call) and _name(node.func) in VALIDATORS:
                found.append((path, node))
    return found


def _imports_the_mark(path: Path) -> bool:
    return any(
        isinstance(item, ast.ImportFrom) and any(alias.name == MARKER for alias in item.names)
        for item in ast.walk(_parse(path))
    )


def _unmarked(package_dir: Path) -> list[str]:
    problems = []
    for path, node in _validators(package_dir):
        where = f"{path.relative_to(package_dir).as_posix()}:{node.lineno}"
        keywords = {keyword.arg: keyword.value for keyword in getattr(node, "keywords", [])}

        # `create_action` has nothing to mark when the validations are switched off
        switch = keywords.get("use_validations")
        if isinstance(switch, ast.Constant) and switch.value is False:
            continue

        # The mark alone, or first in a tuple
        exception = keywords.get("exception")
        first = exception.elts[0] if isinstance(exception, ast.Tuple) and exception.elts else exception
        if first is None or _name(first) != MARKER:
            problems.append(f"{where} does not pass exception={MARKER}")
        elif not _imports_the_mark(path):
            problems.append(f"{where} does not import {MARKER}")
    return problems


def _problems(package_dir: Path) -> list[str]:
    problems = []
    for path, node in _cards(package_dir):
        where = f"{path.relative_to(package_dir).as_posix()}:{node.lineno}"
        keywords = {keyword.arg: keyword.value for keyword in node.keywords}

        # 1. The mark stands first in the tuple of `exception=` and is imported
        exception = keywords.get("exception")
        if not (isinstance(exception, ast.Tuple) and exception.elts and getattr(exception.elts[0], "id", None) == MARKER):
            problems.append(f"{where} exception= must be a tuple that starts with {MARKER}")
        elif not _imports_the_mark(path):
            problems.append(f"{where} does not import {MARKER}")

        # 2. A name, where the card has one, is a literal that can be searched for; a prefix is the author's choice
        name = keywords.get("error_name")
        if name is not None and not (
            isinstance(name, ast.Constant) and isinstance(name.value, str) and re.fullmatch(r"[A-Z][A-Z0-9_]*_ERROR", name.value)
        ):
            problems.append(f"{where} error_name must be a literal in UPPER_SNAKE that ends with _ERROR")
    return problems


def test_the_marker_is_an_empty_class_inheriting_only_from_exception() -> None:
    tree = _parse(PACKAGE_DIR / "exceptions" / f"{MARKER}.py")
    (marker,) = [node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == MARKER]

    assert [ast.unparse(base) for base in marker.bases] == ["Exception"]
    # Nothing but a docstring, `pass` or `...`
    assert all(isinstance(node, ast.Pass) or (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)) for node in marker.body)


def test_the_scan_finds_something_to_check() -> None:
    assert _cards(PACKAGE_DIR) + _validators(PACKAGE_DIR) != []


def test_every_card_carries_the_mark_of_the_library() -> None:
    assert _problems(PACKAGE_DIR) == []


def test_every_validator_is_given_the_mark_of_the_library() -> None:
    assert _unmarked(PACKAGE_DIR) == []


# This scan must be able to fail too
@pytest.mark.parametrize(
    "source",
    [
        "@validate_call\ndef f(): ...",
        "@validate_call(check_return=True)\ndef f(): ...",
        "@validate_dataclass\nclass C: ...",
        "@to_action\ndef f(): ...",
        "A = create_action(f, main_param='x')",
        "@validate_call(exception=ValueError)\ndef f(): ...",
    ],
)
def test_the_scan_reports_a_validator_without_the_mark(source: str, tmp_path: Path) -> None:
    (tmp_path / "x.py").write_text(f"from x import {MARKER}\n{source}\n", encoding="utf-8")

    assert _unmarked(tmp_path) != []


# The scan must be able to fail: each of these small cards is wrong in one way
@pytest.mark.parametrize(
    "card",
    [
        'ParamError(error_name="X_ERROR")',
        "ParamError(exception=ValueError)",
        "errors.ParamError(exception=(ValueError, MARK))",
        'ParamError(error_name=f"{x}_ERROR", exception=(MARK, ValueError))',
        'ParamError(error_name="x", exception=(MARK, ValueError))',
    ],
)
def test_the_scan_reports_a_wrong_card(card: str, tmp_path: Path) -> None:
    (tmp_path / "raise_x.py").write_text(f"from x import {MARKER}\n{card.replace('MARK', MARKER)}\n", encoding="utf-8")

    assert _problems(tmp_path) != []


# OPTIONAL, recommended: the scans read the source, this proves what is really raised. One row per raiser.
# @pytest.mark.parametrize(("raiser", "arguments", "builtin"), [(raise_<error>, (<value>,), ValueError)])
# def test_every_raiser_raises_an_error_with_the_mark(raiser, arguments, builtin) -> None:
#     with pytest.raises(<MARKER>) as caught:
#         raiser(*arguments)
#     assert isinstance(caught.value, builtin)
