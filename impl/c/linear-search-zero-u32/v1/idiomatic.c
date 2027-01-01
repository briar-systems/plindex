#include <stddef.h>
#include <stdint.h>

uint64_t linear_search_zero_u32(const uint32_t *values, size_t n)
{
    size_t i = 0;
    while (i < n && values[i] != 0) {
        ++i;
    }
    return i;
}
