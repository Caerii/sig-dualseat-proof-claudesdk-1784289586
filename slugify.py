def slugify(s: str) -> str:
    """Convert a string into a URL-friendly slug.

    Rules:
    - Lowercase everything.
    - Strip punctuation (keep only alphanumerics and whitespace/hyphens).
    - Collapse runs of whitespace/hyphens into a single hyphen.
    - Trim leading/trailing hyphens.
    """
    raise NotImplementedError("slugify is not implemented yet")
