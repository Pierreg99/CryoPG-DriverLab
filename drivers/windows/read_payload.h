#ifndef CRYO_WINDOWS_READ_PAYLOAD_H
#define CRYO_WINDOWS_READ_PAYLOAD_H
#include <stddef.h>
#if defined(_MSC_VER)
#define CRYO_INLINE static __inline
#else
#define CRYO_INLINE static inline
#endif
#define CRYO_KMDF_MESSAGE "CryoPG virtual read-only device\n"
#define CRYO_UMDF_MESSAGE "CryoPG UMDF virtual device\n"
CRYO_INLINE size_t cryo_read_size(size_t requested, size_t message_size) {
    return requested < message_size ? requested : message_size;
}
CRYO_INLINE size_t cryo_read_copy(void *buffer, size_t capacity, const char *message, size_t message_size, size_t length) {
    size_t i;
    unsigned char *out = (unsigned char *)buffer;
    if (!buffer || !message || length > capacity || length > message_size) return 0;
    for (i = 0; i < length; ++i) out[i] = (unsigned char)message[i];
    return length;
}
#undef CRYO_INLINE
#endif
