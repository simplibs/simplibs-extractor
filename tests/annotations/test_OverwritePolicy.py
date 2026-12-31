from typing import get_args
import pytest
from simplibs.rules import IsTyping
from simplibs.extractor.annotations import OverwritePolicy


@pytest.mark.parametrize("value", ["overwrite", "unique", "backup", "error"])
def test_overwrite_policy_accepts_valid_policies(value) -> None:
    assert IsTyping(OverwritePolicy).is_valid(value)


@pytest.mark.parametrize("value", ["clobber", "skip", "OVERWRITE", "", None, 1])
def test_overwrite_policy_rejects_everything_else(value) -> None:
    assert not IsTyping(OverwritePolicy).is_valid(value)


def test_overwrite_policy_has_exactly_the_five_policies() -> None:
    assert set(get_args(OverwritePolicy)) == {"overwrite", "unique", "backup", "error", "force"}
    assert len(get_args(OverwritePolicy)) == 5
