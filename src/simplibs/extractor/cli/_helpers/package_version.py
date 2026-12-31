from importlib.metadata import PackageNotFoundError, version


def package_version() -> str:
    """Return the installed version of simplibs-extractor.

    Returns:
        The version from the package metadata, or `"unknown"` for code that is not installed.
    """

    # 1. The metadata is the one place the version is written
    try:
        return version("simplibs-extractor")
    except PackageNotFoundError:
        return "unknown"


_DESIGN_NOTES = """
# package_version — For `--version`

## Purpose
A bug report starts with the version. It is read from the metadata, so there
is no second copy to forget.
"""
