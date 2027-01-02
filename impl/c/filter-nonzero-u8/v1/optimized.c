#include <stddef.h>
#include <stdint.h>

uint64_t filter_nonzero_u8(const uint8_t *values, size_t n, uint8_t *out)
{
    size_t written = 0;
    size_t i = 0;
    for (; n - i >= 4; i += 4) {
        const uint8_t a = values[i];
        const uint8_t b = values[i + 1];
        const uint8_t c = values[i + 2];
        const uint8_t d = values[i + 3];
        if (a != 0) {
            out[written++] = a;
        }
        if (b != 0) {
            out[written++] = b;
        }
        if (c != 0) {
            out[written++] = c;
        }
        if (d != 0) {
            out[written++] = d;
        }
    }

    for (; i < n; ++i) {
        if (values[i] != 0) {
            out[written++] = values[i];
        }
    }
    return written;
}
