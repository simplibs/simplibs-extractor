from pathlib import Path
from simplibs.path import is_valid_filename
from simplibs.extractor.constants import DEFAULT_SCRIPT_NAME


def test_value() -> None:
    assert DEFAULT_SCRIPT_NAME == "extract_here.py"
    assert isinstance(DEFAULT_SCRIPT_NAME, str)


def test_is_a_usable_python_file_name() -> None:
    assert is_valid_filename(DEFAULT_SCRIPT_NAME)
    assert Path(DEFAULT_SCRIPT_NAME).suffix == ".py"
