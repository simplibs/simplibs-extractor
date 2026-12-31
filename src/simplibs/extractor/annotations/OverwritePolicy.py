from typing import Literal


OverwritePolicy = Literal["overwrite", "unique", "backup", "error", "force"]
"""What happens when the output file already exists.

`"overwrite"` replaces it atomically, but only if it is an earlier output of
this library (it carries the marker); any other file is refused. `"force"`
replaces whatever is there. `"unique"` writes `name (1).ext` next to
it, `"backup"` keeps the old file as a backup and then replaces it, `"error"`
refuses to write.
"""


_DESIGN_NOTES = """
# OverwritePolicy — Five Answers to "It Already Exists"

## Purpose
The old code knew only `"error"`. The ecosystem already has the building
blocks for the others (`SafeFileWriter`, `make_unique_path`,
`backup_file`), so the policy is a closed, readable choice.

## Default
`"overwrite"` — an extractor is re-run constantly and replaces its own
output. A file it did not write (notes called `extraction.md`, a source file
given as the target) must not be lost by default, so that needs `"force"`.
"""
