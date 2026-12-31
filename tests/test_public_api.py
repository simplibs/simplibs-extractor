import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "extractor"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out by hand and grouped by what they are. Adding or removing one is a decision.
EXPECTED: set[str] = {
    # The mark of the errors
    "SimplibsExtractorError",
    # Running an extraction
    "extract", "extract_many", "extract_here", "generate_local_script",
    # Profiles, formats and languages
    "by_suffix", "get_language", "list_languages", "register_language",
    "expand_profile_keys", "get_profile", "get_renderer", "list_formats", "list_profiles",
    "list_systems", "register_profile", "register_renderer", "load_plugins",
    # Data objects
    "Entry", "ExtractionConfig", "ExtractionResult", "FileReport", "Profile", "RenderContext",
    # Reporting
    "estimate_tokens", "format_summary",
    # Annotations and constants
    "FileStatus", "OutputFormat", "OverwritePolicy", "StepsSpec", "DEFAULT_PROFILE_KEY", "GENERATED_MARKER",
}

# Besides the public names the package shows only its sub-packages.
SUBPACKAGES: set[str] = {
    "annotations", "cli", "constants", "definitions", "exceptions", "logic", "plugins", "registry", "scripts",
    "testing",
}

# The functions and the classes of the root.
CALLABLES: tuple[str, ...] = (
    "extract", "extract_many", "extract_here", "generate_local_script", "get_profile", "get_renderer",
    "list_formats", "list_profiles", "list_systems", "register_profile", "register_renderer", "load_plugins",
    "expand_profile_keys", "estimate_tokens", "format_summary", "by_suffix", "get_language", "list_languages",
    "register_language",
)
CLASSES: tuple[str, ...] = (
    "Entry", "ExtractionConfig", "ExtractionResult", "FileReport", "Profile", "RenderContext",
    "SimplibsExtractorError",
)

# The sub-packages with an `__all__` of their own.
DOMAINS: dict[str, set[str]] = {
    "logic": {
        "resolve_config", "select_sources", "is_generated_file", "read_source", "apply_steps", "by_suffix",
        "steps_for", "RenderContext", "build_tree", "render_markdown", "render_plain", "write_output",
        "estimate_tokens", "format_summary", "extract", "extract_many", "failure_result", "describe_failure",
    },
}

# The names of the root that are the very objects of a sub-package.
ORIGINS: dict[str, str] = {"extract": "logic", "extract_here": "scripts", "load_plugins": "plugins"}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("name", CLASSES)
def test_the_classes_are_classes(name: str) -> None:
    assert isinstance(getattr(package, name), type)


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


def test_run_cli_is_not_in_the_root_but_in_the_cli_package() -> None:
    assert "run_cli" not in package.__all__
    assert not hasattr(package, "run_cli")
    assert callable(importlib.import_module("simplibs.extractor.cli").run_cli)


def test_the_two_constants_have_their_documented_values() -> None:
    assert package.DEFAULT_PROFILE_KEY == "generic/all"
    assert package.GENERATED_MARKER == "simplibs-extractor:generated"


def test_the_package_can_be_run_as_a_module() -> None:
    assert (Path(package.__file__).parent / "__main__.py").is_file()
    assert importlib.import_module("simplibs.extractor.__main__").run_cli is importlib.import_module("simplibs.extractor.cli").run_cli
