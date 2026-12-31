from typing import get_args
import pytest
from simplibs.rules import IsTyping
from simplibs.extractor.annotations import FileStatus


@pytest.mark.parametrize("value", ["ok", "partial", "skipped", "error"])
def test_file_status_accepts_valid_outcomes(value) -> None:
    assert IsTyping(FileStatus).is_valid(value)


@pytest.mark.parametrize("value", ["success", "failed", "OK", "", None, 1])
def test_file_status_rejects_everything_else(value) -> None:
    assert not IsTyping(FileStatus).is_valid(value)


def test_file_status_has_exactly_the_four_outcomes() -> None:
    assert set(get_args(FileStatus)) == {"ok", "partial", "skipped", "error"}
    assert len(get_args(FileStatus)) == 4
