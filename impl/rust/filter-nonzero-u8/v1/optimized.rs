pub fn filter_nonzero_u8(values: &[u8], out: &mut [u8]) -> u64 {
    let mut chunks = values.chunks_exact(4);
    let mut written = 0;
    for chunk in &mut chunks {
        if chunk[0] != 0 {
            out[written] = chunk[0];
            written += 1;
        }
        if chunk[1] != 0 {
            out[written] = chunk[1];
            written += 1;
        }
        if chunk[2] != 0 {
            out[written] = chunk[2];
            written += 1;
        }
        if chunk[3] != 0 {
            out[written] = chunk[3];
            written += 1;
        }
    }

    for &value in chunks.remainder() {
        if value != 0 {
            out[written] = value;
            written += 1;
        }
    }
    written as u64
}
