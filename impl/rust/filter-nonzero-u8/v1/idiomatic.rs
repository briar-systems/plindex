pub fn filter_nonzero_u8(values: &[u8], out: &mut [u8]) -> u64 {
    let mut written = 0;
    for &value in values {
        if value != 0 {
            out[written] = value;
            written += 1;
        }
    }
    written as u64
}
