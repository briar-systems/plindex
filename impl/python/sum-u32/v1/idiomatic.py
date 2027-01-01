def sum_u32(values: list[int]) -> int:
    """Return the exact sum of validated unsigned 32-bit integers."""
    # The built-in sum may use native runtime code.
    return sum(values)
