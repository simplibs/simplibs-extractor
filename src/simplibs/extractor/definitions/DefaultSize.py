class DefaultSize(int):
    """A size limit the caller did not choose.

    An `int` in every other way; `resolve_config` recognizes by the type that a
    profile may replace it.
    """


_DESIGN_NOTES = """
# DefaultSize — A Limit Nobody Chose

## Purpose
`ExtractionConfig.max_file_size` needs a number as its default, and a profile
may replace that number. Comparing values cannot tell the default apart from
the same number written by the caller; the type can.

## Why a Subclass of `int`
The field keeps its public value (`config.max_file_size == 1_000_000`), its
annotation and its validation. `dataclasses.replace` passes the same object on,
so the mark survives every changed copy.

## The Resolved Value Keeps the Mark
A limit taken from a profile is still not the caller's choice. A resolved
config used again with another profile gets that profile's limit.

## Not Public
Only `ExtractionConfig` and `resolve_config` use it.
"""
