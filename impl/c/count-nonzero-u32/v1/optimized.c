#include <stddef.h>
#include <stdint.h>

uint64_t count_nonzero_u32(const uint32_t *values, size_t n)
{
    /* Four independent counts each fit in 32 bits since n <= UINT32_MAX. */
    uint32_t a = 0, b = 0, c = 0, d = 0;
    while (n >= 4) {
        a += values[0] != 0;
        b += values[1] != 0;
        c += values[2] != 0;
        d += values[3] != 0;
        values += 4;
        n -= 4;
    }

    uint64_t count = (a + b) + (c + d);
    for (size_t i = 0; i < n; ++i) {
        count += values[i] != 0;
    }
    return count;
}
