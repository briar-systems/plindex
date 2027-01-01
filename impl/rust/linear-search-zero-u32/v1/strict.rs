/// Scan forward and return the first zero's index or the input length.
pub fn linear_search_zero_u32(values: &[u32]) -> u64 {
    let n = values.len() as u64;
    let mut i = 0u64;
    while i < n {
        if values[i as usize] == 0 {
            return i;
        }
        i += 1;
    }
    n
}
