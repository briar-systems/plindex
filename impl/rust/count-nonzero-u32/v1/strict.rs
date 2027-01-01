/// Count nonzero elements in input order.
pub fn count_nonzero_u32(values: &[u32]) -> u64 {
    let n = values.len() as u64;
    let mut count = 0u64;
    let mut i = 0u64;
    while i < n {
        if values[i as usize] != 0 {
            count += 1;
        }
        i += 1;
    }
    count
}
