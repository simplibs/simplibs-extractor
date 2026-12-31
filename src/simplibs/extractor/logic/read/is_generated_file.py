import re
from contextlib import closing
from itertools import islice
from pathlib import Path
from simplibs.file import iter_lines
# Outers
from ...constants import GENERATED_MARKER, MARKER_SCAN_LINES


# The marker alone on its line, bare or inside a comment (`<!-- -->`, `#`, `//`, `/* */`, `--`, `;`)
_MARKER_LINE = re.compile(
    rf"\ufeff?\s*(?:<!--|#|//|/\*|--|;)?\s*{re.escape(GENERATED_MARKER)}\s*(?:-->|\*/)?\s*"
)


def is_generated_file(path: Path) -> bool:
    """Check whether a file is an output of this library.

    Only the first lines are read, so the check is cheap even for a huge output.

    Args:
        path: The file to check.

    Returns:
        True if one of the first `MARKER_SCAN_LINES` lines holds `GENERATED_MARKER`
        and nothing else but comment signs.
    """

    # 1. Stream the head only; undecodable bytes become replacement characters, never an error
    lines = iter_lines(path, errors="replace")
    with closing(lines):
        head = list(islice(lines, MARKER_SCAN_LINES))

    # 2. A mention inside code or prose is not a marker: the whole line has to match
    return any(_MARKER_LINE.fullmatch(line) for line in head)


_DESIGN_NOTES = """
# is_generated_file — "Did We Write This?"

## Purpose
An output in the scanned folder must not be read as input, whatever it is
called (`extraction (1).md`, a backup). The marker identifies it.

## The Whole Line, Not a Substring
A source that only mentions the marker (a constant, a sentence in a README)
must not vanish from the output, and since `overwrite` relies on this check,
it must not be replaced either. The comment signs are listed so that a
renderer of another format can still mark its output.

## Lazy on Purpose
`iter_lines` reads in blocks and the stream is closed right after the head,
so a multi-megabyte output costs a few kilobytes.

## `errors="replace"`
This is a question about a marker, not a read of the content. A file with an
odd byte near its start can still be checked; whether it can be *read* is
decided later, by `read_text`.
"""
