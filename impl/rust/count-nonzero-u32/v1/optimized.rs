/// Count in four independent lanes. Even the combined count fits in u32.
pub fn count_nonzero_u32(values: &[u32]) -> u64 {
    let mut chunks = values.chunks_exact(4);
    let mut counts = [0u32; 4];
    for chunk in &mut chunks {
        counts[0] += u32::from(chunk[0] != 0);
        counts[1] += u32::from(chunk[1] != 0);
        counts[2] += u32::from(chunk[2] != 0);
        counts[3] += u32::from(chunk[3] != 0);
    }

    let mut count = (counts[0] + counts[1]) + (counts[2] + counts[3]);
    for &value in chunks.remainder() {
        count += u32::from(value != 0);
    }
    u64::from(count)
}
