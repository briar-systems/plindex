def linear_search_zero_u32(values: list[int]) -> int:
    """Return the first zero's index or the list length if absent."""
    for i, value in enumerate(values):
        if value == 0:
            return i
    return len(values)
