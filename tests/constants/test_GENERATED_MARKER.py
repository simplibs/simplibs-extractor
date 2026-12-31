from simplibs.extractor.constants import GENERATED_MARKER


def test_value() -> None:
    assert GENERATED_MARKER == "simplibs-extractor:generated"
    assert isinstance(GENERATED_MARKER, str)