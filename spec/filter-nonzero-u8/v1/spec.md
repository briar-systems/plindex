# filter-nonzero-u8 v1: filter nonzero bytes

This task takes a read-only sequence of n unsigned bytes, with n in [0, 4294967295] and each value in [0, 255]. Write every nonzero byte to the start of `out` in input order, keeping duplicates. Return the number of bytes written as an exact unsigned 64-bit integer k in [0, n]. Leave the input and the suffix `out[k..n]` unchanged. Empty and all-zero inputs return zero without writing anything. There is no rounding, tolerance or wraparound.

The caller rejects out-of-range lengths or values, booleans and non-integers before calling `filter_nonzero_u8`. The function has no error result. The caller supplies contiguous input and output arrays of n bytes each. They must not overlap. For pointer-based interfaces, either pointer may be null only when n is zero.

Each call in a batch has its own output array. The caller zeroes all output arrays before each batch. The boundary runs from function entry through return. Decoding, validation, input construction, output allocation, zeroing and result checking are outside it. Every call must process the entire input independently without allocating, recognizing fixtures or reusing earlier results.

## Strict method

Use a single thread, a u64 length and two u64 indices. Make one forward pass, reading each byte once and writing only retained bytes. No helpers, temporary arrays or manual unrolling.

```text
i: u64 = 0
k: u64 = 0
while i < n:
    value: u8 = values[i]
    if value != 0:
        out[k] = value
        k = k + 1
    i = i + 1
return k
```

## Verification

The [correctness cases](kernel.json) pair JSON input arrays with `expected` arrays containing only the retained bytes. Independently check that each expected array is a subsequence of the input, contains no zeros and has length n minus the frequency of zero. Together these checks establish order and multiplicity.

For each call, compare the return value with the expected array length and the output prefix with the expected bytes. Check that every remaining output byte is still zero and that the input matches its original contents. Review the required work separately.
