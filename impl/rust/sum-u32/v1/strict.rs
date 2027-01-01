/// Sum the validated input in order, widening before addition.
pub fn sum_u32(values: &[u32]) -> u64 {
    let n = values.len() as u64;
    let mut total = 0u64;
    let mut i = 0u64;
    while i < n {
        total += values[i as usize] as u64;
        i += 1;
    }
    total
}
