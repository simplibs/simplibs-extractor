from typing import Final


SECRET_FILE_PATTERNS: Final[tuple[str, ...]] = (
    ".env",
    ".env.*",
    "*.pem",
    "*.key",
    "*.ppk",
    "id_rsa",
    "id_dsa",
    "id_ecdsa",
    "id_ed25519",
    ".netrc",
    ".pypirc",
    ".git-credentials",
)
"""Lowercase file-name patterns (`fnmatch`) of files that usually hold secrets."""


SECRET_EXAMPLE_NAMES: Final[frozenset[str]] = frozenset({
    ".env.example",
    ".env.sample",
    ".env.template",
    ".env.dist",
})
"""Names that match a pattern but are meant to be shared."""


_DESIGN_NOTES = """
# SECRET_FILE_PATTERNS — What Should Not Travel

## Purpose
An output is often pasted into a language model or a chat. Keys and passwords
must not go with it by accident.

## Short on Purpose
Only names that rarely mean anything else. It is a safety net, not a secret
scanner: a password written inside an ordinary file is not found.
"""
