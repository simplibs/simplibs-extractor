import pytest
from simplibs.extractor.logic._commons import clean_name


@pytest.mark.parametrize("name", ["src/a.py", "Příliš žluťoučký.md", "we`ird (1).txt"])
def test_an_ordinary_name_is_unchanged(name) -> None:
    assert clean_name(name) == name


@pytest.mark.parametrize("char", ["\n", "\r", "\t", "\u2028", "\udcff"])
def test_an_unprintable_character_is_replaced(char) -> None:
    assert clean_name(f"a{char}b") == "a?b"
