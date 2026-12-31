import pytest
from simplibs.extractor.definitions import is_suffix_key


@pytest.mark.parametrize("value", ["*", ".py", ".md", ".d", ".py3", ".gz", ".yaml"])
def test_is_suffix_key_accepts_fallback_and_lowercase_suffixes(value) -> None:
    assert is_suffix_key(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "",        # empty
        ".",       # a dot alone
        "py",      # missing dot
        ".PY",     # uppercase can never match (suffixes are lowercased before the lookup)
        ".Py",
        "**",
        "*.py",
        " .py",    # padded in front
    ],
)
def test_is_suffix_key_rejects_keys_that_can_never_match(value) -> None:
    assert is_suffix_key(value) is False


@pytest.mark.parametrize("value", [None, 5, b".py", [".py"], (".py",)])
def test_is_suffix_key_rejects_non_strings_without_raising(value) -> None:
    assert is_suffix_key(value) is False
