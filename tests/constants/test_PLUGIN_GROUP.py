from simplibs.extractor.constants import PLUGIN_GROUP


def test_value() -> None:
    assert PLUGIN_GROUP == "simplibs.extractor.plugins"
    assert isinstance(PLUGIN_GROUP, str)