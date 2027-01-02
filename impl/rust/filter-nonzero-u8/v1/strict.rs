pub fn filter_nonzero_u8(values: &[u8], out: &mut [u8]) -> u64 {
    let n = values.len() as u64;
    let mut i = 0u64;
    let mut k = 0u64;
    while i < n {
        let value = values[i as usize];
        if value != 0 {
            out[k as usize] = value;
            k += 1;
        }
        i += 1;
    }
    k
}
