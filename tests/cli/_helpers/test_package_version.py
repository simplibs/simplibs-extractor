import sys
from importlib.metadata import PackageNotFoundError
from simplibs.extractor.cli._helpers import package_version

MODULE = sys.modules["simplibs.extractor.cli._helpers.package_version"]


def test_returns_a_text() -> None:
    assert package_version()


def test_code_that_is_not_installed_says_unknown(monkeypatch) -> None:
    def missing(name):
        raise PackageNotFoundError(name)

    monkeypatch.setattr(MODULE, "version", missing)
    assert package_version() == "unknown"
