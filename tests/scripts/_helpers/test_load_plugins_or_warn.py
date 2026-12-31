import sys
import warnings
import pytest
from simplibs.extractor.scripts._helpers import load_plugins_or_warn

MODULE = sys.modules["simplibs.extractor.scripts._helpers.load_plugins_or_warn"]


def test_a_failed_add_on_is_warned_about(monkeypatch) -> None:
    monkeypatch.setattr(MODULE, "load_plugins", lambda: ([], {"broken": "ImportError: x"}))
    with pytest.warns(UserWarning, match="'broken' did not load: ImportError: x"):
        load_plugins_or_warn()


def test_nothing_failed_nothing_said(monkeypatch) -> None:
    monkeypatch.setattr(MODULE, "load_plugins", lambda: (["fine"], {}))
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        load_plugins_or_warn()
