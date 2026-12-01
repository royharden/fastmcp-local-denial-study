"""Model denial reasons for a fixed, in-memory scope policy."""


def missing_required_scopes(
    required: frozenset[str], granted: frozenset[str]
) -> frozenset[str]:
    """Return the missing scopes that cause denial in the synthetic model."""
    return required - granted
