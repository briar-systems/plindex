#include <stddef.h>
#include <stdint.h>

uint64_t linear_search_zero_u32(const uint32_t *values, size_t n)
{
    for (uint64_t i = 0; i < n; ++i) {
        if (values[i] == 0) {
            return i;
        }
    }
    return n;
}
