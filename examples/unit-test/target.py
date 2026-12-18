def resolve_damage(raw_damage: int, armor: int) -> int:
    """Return incoming damage after armor, clamped to zero."""
    return max(0, raw_damage - armor)
