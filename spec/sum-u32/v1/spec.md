# sum-u32 v1: sum of unsigned integers

This task takes a read-only sequence of 0 to 2^32 - 1 integers. Each value is in [0, 4294967295]. Return their exact sum as a number in the unsigned 64-bit range. The empty sum is zero. Even the maximum sum, (2^32 - 1)^2, fits. There is no rounding, tolerance or wraparound.

The caller validates the input and prepares it in memory before calling `sum_u32`. Reject out-of-range lengths or values, booleans and non-integers before the call. The function has no error result. It must include every element once, without mutating the input or recognizing fixtures. The boundary runs from function entry through return. Decoding, input construction, validation and checking the result are outside it.

## Strict method

Borrow one contiguous, naturally aligned array of native-endian u32 values and a u64 count. Use a single thread, a u64 index and one u64 accumulator. No allocation, copying, helpers or manual unrolling.
For pointer-based interfaces, a null pointer is valid only for an empty sequence.

```text
total: u64 = 0
i: u64 = 0
while i < n:
    total = total + widen_to_u64(values[i])
    i = i + 1
return total
```

## Verification

The [correctness cases](kernel.json) pair fixed JSON integer arrays with expected integer results. Check each expected value by summing with arbitrary precision. For `edge`, two copies of 2^32 - 1 plus 1 and 2^31 give 10737418239. This case covers a full group of four and a tail. A separate isolated review must compare actual returns with these values and check the required work.
