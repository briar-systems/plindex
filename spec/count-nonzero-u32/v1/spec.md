# count-nonzero-u32 v1: count nonzero unsigned integers

This task takes a read-only sequence of n unsigned 32-bit integers, with both n and each value in [0, 4294967295]. Return the number of elements unequal to zero as an exact unsigned 64-bit integer. Count repeated values separately. The result is in [0, n], including zero for empty input. There is no rounding, tolerance or wraparound.

The caller prepares the input in memory and rejects out-of-range lengths or values, booleans and non-integers before calling `count_nonzero_u32`. The function has no error result. Account for every element once, without mutating the input or recognizing fixtures. The boundary runs from function entry through return. Decoding, input construction, validation and result checking are outside it.

## Strict method

Borrow a contiguous, naturally aligned array of native-endian u32 values and a u64 count. A null pointer is valid only for an empty sequence. Use a single thread, a u64 index and one u64 accumulator. No allocation, copying, helpers or manual unrolling.

```text
count: u64 = 0
i: u64 = 0
while i < n:
    if values[i] != 0:
        count = count + 1
    i = i + 1
return count
```

## Verification

The [correctness cases](kernel.json) pair JSON integer arrays with expected integer results. Independently subtract the frequency of zero from the array length. For `mixed`, five elements minus two zeros gives three. Compare actual returns with the expected results and review the required work separately.
