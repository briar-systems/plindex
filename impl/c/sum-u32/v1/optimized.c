#include <stddef.h>
#include <stdint.h>

uint64_t sum_u32(const uint32_t *values, size_t n)
{
    /* Four independent partial sums fit because all terms are nonnegative. */
    uint64_t a = 0, b = 0, c = 0, d = 0;
    while (n >= 4) {
        a += values[0];
        b += values[1];
        c += values[2];
        d += values[3];
        values += 4;
        n -= 4;
    }

    uint64_t total = (a + b) + (c + d);
    for (size_t i = 0; i < n; ++i) {
        total += values[i];
    }
    return total;
}
