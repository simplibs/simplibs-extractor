from simplibs.extractor.constants import SECRET_EXAMPLE_NAMES, SECRET_FILE_PATTERNS


def test_patterns_and_examples_are_lowercase() -> None:
    assert all(name == name.lower() for name in (*SECRET_FILE_PATTERNS, *SECRET_EXAMPLE_NAMES))
