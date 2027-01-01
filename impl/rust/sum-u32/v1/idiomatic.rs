/// Sum widened values with the standard iterator reduction.
pub fn sum_u32(values: &[u32]) -> u64 {
    values.iter().copied().map(u64::from).sum()
}
