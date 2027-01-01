def count_nonzero_u32(values: list[int]) -> int:
    """Count nonzero elements in a validated list of unsigned 32-bit integers."""
    # list.count may scan in native runtime code.
    return len(values) - values.count(0)
