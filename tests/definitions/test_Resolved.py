from dataclasses import FrozenInstanceError
from pathlib import Path
import pytest
from simplibs.extractor.definitions import ExtractionConfig, Profile, Resolved


def _resolved() -> Resolved:
    config = ExtractionConfig(source=Path("project"))
    return Resolved(config, Profile("python", "code"), "markdown")


def test_resolved_keeps_its_three_values() -> None:
    resolved = _resolved()
    assert isinstance(resolved.config, ExtractionConfig)
    assert isinstance(resolved.profile, Profile)
    assert resolved.format == "markdown"


def test_resolved_is_frozen() -> None:
    with pytest.raises(FrozenInstanceError):
        _resolved().format = "plain"  # type: ignore[misc]


def test_resolved_uses_slots() -> None:
    assert not hasattr(_resolved(), "__dict__")
