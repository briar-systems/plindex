# linear-search-zero-u32 v1: linear search for zero

This algorithm takes a read-only sequence of n unsigned 32-bit integers, with both n and each value in [0, 4294967295]. Return the zero-based index of the first element equal to zero, or n if absent. The exact unsigned 64-bit result is in [0, n]. Empty input returns zero. There is no rounding, tolerance or wraparound.

The caller prepares the input in memory and rejects out-of-range lengths or values, booleans and non-integers before calling `linear_search_zero_u32`. The function has no error result. The boundary runs from function entry through return. Decoding, input construction, validation and result checking are outside it.

Every goal must perform a forward linear search without mutating the input or recognizing fixtures. Test whole elements in order and stop at the first match. Optimized code may unroll consecutive tests with early returns. Do not scan the suffix after a match, build an index, reorder the input or substitute another search algorithm.

## Strict method

Borrow a contiguous, naturally aligned array of native-endian u32 values and a u64 count. A null pointer is valid only for an empty sequence. Use a single thread and a u64 index. No allocation, copying, helpers or manual unrolling.

```text
i: u64 = 0
while i < n:
    if values[i] == 0:
        return i
    i = i + 1
return n
```

## Verification

The [correctness cases](kernel.json) pair JSON integer arrays with expected integer results. Verify each result r by checking that 0 <= r <= n, every element before r is nonzero and either r equals n or element r is zero. For `multiple`, only index 2 satisfies all three conditions. Compare actual returns with the expected results and review scan order and early exit separately.
