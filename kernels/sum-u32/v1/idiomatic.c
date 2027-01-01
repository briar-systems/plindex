#include <stddef.h>
#include <stdint.h>

uint64_t sum_u32(const uint32_t *values, size_t n)
{
    uint64_t total = 0;
    while (n > 0) {
        total += *values++;
        --n;
    }
    return total;
}
