/// Unroll the forward scan four tests at a time, exiting on the first match.
pub fn linear_search_zero_u32(values: &[u32]) -> u64 {
    let mut chunks = values.chunks_exact(4);
    let mut i = 0u64;
    for chunk in &mut chunks {
        if chunk[0] == 0 {
            return i;
        }
        if chunk[1] == 0 {
            return i + 1;
        }
        if chunk[2] == 0 {
            return i + 2;
        }
        if chunk[3] == 0 {
            return i + 3;
        }
        i += 4;
    }

    for &value in chunks.remainder() {
        if value == 0 {
            return i;
        }
        i += 1;
    }
    i
}
