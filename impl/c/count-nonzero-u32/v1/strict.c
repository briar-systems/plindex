#include <stddef.h>
#include <stdint.h>

uint64_t count_nonzero_u32(const uint32_t *values, size_t n)
{
    uint64_t count = 0;
    for (uint64_t i = 0; i < n; ++i) {
        if (values[i] != 0) {
            ++count;
        }
    }
    return count;
}
