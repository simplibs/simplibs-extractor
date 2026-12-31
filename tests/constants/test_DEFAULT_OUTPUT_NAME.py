from simplibs.path import is_valid_filename
from simplibs.extractor.constants import DEFAULT_OUTPUT_NAME


def test_value() -> None:
    assert DEFAULT_OUTPUT_NAME == "extraction.md"
    assert isinstance(DEFAULT_OUTPUT_NAME, str)


def test_is_a_usable_file_name() -> None:
    assert is_valid_filename(DEFAULT_OUTPUT_NAME)
