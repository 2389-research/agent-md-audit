"""Page slug helpers."""

import re


def slug(title):
    """Lower-case a title and join its words with hyphens."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
