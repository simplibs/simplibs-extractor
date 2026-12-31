import warnings
# Outers
from ...plugins import load_plugins


def load_plugins_or_warn() -> None:
    """Load the installed add-ons and warn about each one that failed."""

    # 1. A failed add-on does not stop the run, but its reason must not get lost
    _, failed = load_plugins()
    for name, reason in failed.items():
        warnings.warn(f"The add-on '{name}' did not load: {reason}", stacklevel=3)


_DESIGN_NOTES = """
# load_plugins_or_warn — Say Why a Profile Is Missing

## Purpose
Without this, a broken add-on shows up only as "profile not found".

## Why a Warning
A script has no logger by default, and `warnings` is visible without one.
"""
