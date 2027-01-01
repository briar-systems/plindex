/// Count nonzero elements with the standard iterator filter.
pub fn count_nonzero_u32(values: &[u32]) -> u64 {
    values.iter().filter(|&&value| value != 0).count() as u64
}
