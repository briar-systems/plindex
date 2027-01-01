#include <stddef.h>
#include <stdint.h>

uint64_t linear_search_zero_u32(const uint32_t *values, size_t n)
{
    /* Unroll four tests per loop, keeping each early return in order. */
    size_t i = 0;
    for (; n - i >= 4; i += 4) {
        if (values[i] == 0) {
            return i;
        }
        if (values[i + 1] == 0) {
            return i + 1;
        }
        if (values[i + 2] == 0) {
            return i + 2;
        }
        if (values[i + 3] == 0) {
            return i + 3;
        }
    }

    for (; i < n; ++i) {
        if (values[i] == 0) {
            return i;
        }
    }
    return n;
}
