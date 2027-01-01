#include <stddef.h>
#include <stdint.h>

uint64_t count_nonzero_u32(const uint32_t *values, size_t n)
{
    uint64_t count = 0;
    for (size_t i = 0; i < n; ++i) {
        count += values[i] != 0;
    }
    return count;
}
