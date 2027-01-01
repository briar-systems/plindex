/// Find the first zero with the standard iterator's short-circuiting search.
pub fn linear_search_zero_u32(values: &[u32]) -> u64 {
    values
        .iter()
        .position(|&value| value == 0)
        .unwrap_or(values.len()) as u64
}
