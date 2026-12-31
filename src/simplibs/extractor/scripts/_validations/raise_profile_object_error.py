from typing import Any, NoReturn
from simplibs.exception import ParamError
# Outers
from ...exceptions import SimplibsExtractorError


def raise_profile_object_error(value: Any) -> NoReturn:
    """Raise ParamError when a local script is asked for something that is not a profile key.

    Args:
        value: The rejected profile.
    """

    # 1. Raise structured ParamError wrapping a TypeError
    raise ParamError(
        error_name="EXTRACTOR_CONFIG_INVALID_ERROR",
        label="parameter 'profile'",
        value=value,
        problem="A script stores only the key of a profile, not the profile object.",
        expected="A registered profile key ('python/code-clean'), or None.",
        how_to_fix=(
            "Pass the key of a profile that an installed add-on registers.",
            "For a profile of your own, write the script yourself and pass the object to extract_here().",
        ),
        exception=(SimplibsExtractorError, TypeError),
    )


_DESIGN_NOTES = """
# raise_profile_object_error — A Script Could Not Find It Again

## Purpose
The script runs in a new process, where an object built by the caller does not
exist.
"""
