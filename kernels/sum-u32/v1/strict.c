#include <stddef.h>
#include <stdint.h>

uint64_t sum_u32(const uint32_t *values, size_t n)
{
    uint64_t total = 0;
    for (size_t i = 0; i < n; ++i) {
        total += (uint64_t)values[i];
    }
    return total;
}
