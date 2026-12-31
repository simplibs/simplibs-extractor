import unicodedata


# Control characters, undecodable bytes of a file name (surrogates), line and paragraph separators
_UNPRINTABLE = frozenset({"Cc", "Cs", "Zl", "Zp"})


def clean_name(name: str) -> str:
    """Make a file name safe to show on one line.

    Args:
        name: A file name or a relative path.

    Returns:
        The name with every character that would break a line or the encoding replaced by `?`.
    """

    # 1. Character by character; everything else stays as it is
    return "".join("?" if unicodedata.category(char) in _UNPRINTABLE else char for char in name)


_DESIGN_NOTES = """
# clean_name — A Name Is Data, Not Layout

## Purpose
Linux allows a line break or a stray byte in a file name. Shown as they are,
they would break the tree, a heading or the write of the whole output.
The path in the report keeps the real name.
"""
