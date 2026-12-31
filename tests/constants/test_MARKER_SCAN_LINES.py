from simplibs.extractor.constants import MARKER_SCAN_LINES


def test_value() -> None:
    assert MARKER_SCAN_LINES == 3
    assert isinstance(MARKER_SCAN_LINES, int)