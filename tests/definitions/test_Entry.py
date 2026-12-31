from dataclasses import FrozenInstanceError, replace
import pytest
from simplibs.extractor.definitions import Entry


def test_entry_keeps_its_three_values() -> None:
    entry = Entry("src/a.py", ".py", "print(1)\n")
    assert (entry.relative, entry.suffix, entry.text) == ("src/a.py", ".py", "print(1)\n")


def test_entry_is_frozen() -> None:
    entry = Entry("a.txt", ".txt", "x")
    with pytest.raises(FrozenInstanceError):
        entry.text = "y"  # type: ignore[misc]


def test_entry_uses_slots() -> None:
    assert not hasattr(Entry("a.txt", ".txt", "x"), "__dict__")


def test_entries_with_the_same_values_are_equal() -> None:
    entry = Entry("a.txt", ".txt", "x")
    assert entry == Entry("a.txt", ".txt", "x")
    assert entry != replace(entry, text="y")
