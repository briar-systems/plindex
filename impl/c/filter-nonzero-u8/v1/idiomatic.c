#include <stddef.h>
#include <stdint.h>

uint64_t filter_nonzero_u8(const uint8_t *values, size_t n, uint8_t *out)
{
    size_t written = 0;
    for (size_t i = 0; i < n; ++i) {
        if (values[i] != 0) {
            out[written++] = values[i];
        }
    }
    return written;
}
