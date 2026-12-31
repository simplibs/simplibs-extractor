from simplibs.extractor.constants import DEFAULT_MAX_FILE_SIZE


def test_value() -> None:
    assert DEFAULT_MAX_FILE_SIZE == 1_000_000
    assert isinstance(DEFAULT_MAX_FILE_SIZE, int)