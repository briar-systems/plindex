/// Sum four independent lanes, then add the remaining elements.
pub fn sum_u32(values: &[u32]) -> u64 {
    let mut chunks = values.chunks_exact(4);
    let mut sums = [0u64; 4];
    for chunk in &mut chunks {
        sums[0] += u64::from(chunk[0]);
        sums[1] += u64::from(chunk[1]);
        sums[2] += u64::from(chunk[2]);
        sums[3] += u64::from(chunk[3]);
    }

    let mut total = (sums[0] + sums[1]) + (sums[2] + sums[3]);
    for &value in chunks.remainder() {
        total += u64::from(value);
    }
    total
}
