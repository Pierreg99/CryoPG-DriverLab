#include "read_payload.h"
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr, "line %d: %s\n", __LINE__, #x); return 1; } } while (0)
int main(void) {
    const char *messages[] = {CRYO_KMDF_MESSAGE, CRYO_UMDF_MESSAGE};
    unsigned char out[128];
    size_t m, requested, cap, i, n, expected;
    for (m = 0; m < 2; ++m) {
        const size_t len = strlen(messages[m]);
        for (requested = 0; requested <= 128; ++requested) {
            n = cryo_read_size(requested, len);
            CHECK(n == (requested < len ? requested : len));
            for (cap = 0; cap <= sizeof(out); ++cap) {
                memset(out, 0xA5, sizeof(out));
                expected = cap >= n ? n : 0;
                CHECK(cryo_read_copy(out, cap, messages[m], len, n) == expected);
                CHECK(memcmp(out, messages[m], expected) == 0);
                for (i = expected; i < sizeof(out); ++i) CHECK(out[i] == 0xA5);
            }
        }
        CHECK(cryo_read_size(SIZE_MAX, len) == len);
        CHECK(cryo_read_copy(NULL, len, messages[m], len, len) == 0);
        CHECK(cryo_read_copy(out, len, NULL, len, len) == 0);
        CHECK(cryo_read_copy(out, sizeof(out), messages[m], len, len + 1) == 0);
    }
    puts("CRYO_WINDOWS_READ_MODEL_PASS");
    return 0;
}
