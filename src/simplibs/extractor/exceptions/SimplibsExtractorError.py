class SimplibsExtractorError(Exception):
    """The mark of simplibs-extractor on the errors raised in its name.

    `except SimplibsExtractorError` catches the cards of this library and the
    refusals of its validated parameters; `except SimpleError` catches the
    errors of all simplibs libraries. A missing or extra argument stays a plain
    `TypeError`, and what a step or a renderer of your own raises stays what it is.
    """


_DESIGN_NOTES = """
# SimplibsExtractorError — Where an Error Comes From

## Purpose
Lets a caller catch the errors of this library alone.

## Only a Mark
It inherits from `Exception` and holds nothing. The class of an error, its
card and the built-in it wraps stay as they are; the mark joins the parents.
"""
