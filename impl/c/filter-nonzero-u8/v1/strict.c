#include <stddef.h>
#include <stdint.h>

uint64_t filter_nonzero_u8(const uint8_t *values, size_t n, uint8_t *out)
{
    uint64_t k = 0;
    for (uint64_t i = 0; i < n; ++i) {
        const uint8_t value = values[i];
        if (value != 0) {
            out[k] = value;
            ++k;
        }
    }
    return k;
}
