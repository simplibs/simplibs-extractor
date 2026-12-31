from pathlib import Path
from typing import NoReturn
from simplibs.exception import AlreadyExistsError
# Outers
from ....exceptions import SimplibsExtractorError


def raise_target_not_generated_error(path: Path) -> NoReturn:
    """Raise AlreadyExistsError when `overwrite` would destroy a file the library did not write.

    Args:
        path: The existing file.
    """

    # 1. Raise structured AlreadyExistsError wrapping a FileExistsError
    raise AlreadyExistsError(
        error_name="EXTRACTOR_TARGET_NOT_GENERATED_ERROR",
        label=f"output '{path}'",
        value=str(path),
        problem=f"The file '{path}' exists and was not written by simplibs-extractor.",
        expected="A new path, or an earlier output (with the marker in its first lines).",
        how_to_fix=(
            "Choose a different output folder or name.",
            "Use overwrite='force' (--overwrite force) if the file may be lost, or 'backup' to keep it.",
            "A renderer of your own has to write GENERATED_MARKER in its first lines.",
        ),
        exception=(SimplibsExtractorError, FileExistsError),
    )


_DESIGN_NOTES = """
# raise_target_not_generated_error — Somebody Else's File

## Purpose
An output name such as `extraction.md` can belong to a file a person wrote.
Replacing it silently would be data loss.
"""
