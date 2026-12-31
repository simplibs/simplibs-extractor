from fnmatch import fnmatchcase
# Outers
from ...constants import SECRET_EXAMPLE_NAMES, SECRET_FILE_PATTERNS


def is_secret_file(name: str) -> bool:
    """Check whether a file name suggests that the file holds secrets.

    Args:
        name: The file name without folders (`".env.local"`).

    Returns:
        True for a name that matches `SECRET_FILE_PATTERNS` and is not an example file;
        the case is ignored.
    """

    # 1. Example files are written to be shared
    lowered = name.lower()
    if lowered in SECRET_EXAMPLE_NAMES:
        return False

    # 2. Any pattern is enough
    return any(fnmatchcase(lowered, pattern) for pattern in SECRET_FILE_PATTERNS)


_DESIGN_NOTES = """
# is_secret_file — A Question About the Name

## Purpose
Decides without opening the file, so a secret is never even read.
"""
