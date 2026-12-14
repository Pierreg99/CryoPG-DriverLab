#ifndef CRYO_DRIVER_H
#define CRYO_DRIVER_H
#include <stddef.h>
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
typedef enum { CRYO_OK=0, CRYO_INVALID=-1, CRYO_STATE=-2, CRYO_RANGE=-3, CRYO_IO=-4 } cryo_status;
typedef enum { CRYO_DETACHED, CRYO_READY, CRYO_ACTIVE, CRYO_FAULT } cryo_state;
enum { CRYO_CAPACITY=4096, CRYO_PROFILE_COUNT=12 };
typedef struct { const char *name; size_t capacity; size_t alignment; } cryo_profile;
typedef struct { cryo_state state; size_t profile; unsigned long operations; unsigned long errors; uint8_t bytes[CRYO_CAPACITY]; } cryo_device;
const cryo_profile *cryo_get_profile(size_t index);
cryo_status cryo_init(cryo_device *d, size_t index);
cryo_status cryo_start(cryo_device *d);
cryo_status cryo_stop(cryo_device *d);
cryo_status cryo_reset(cryo_device *d);
cryo_status cryo_fault(cryo_device *d);
cryo_status cryo_write(cryo_device *d, size_t offset, const void *data, size_t length);
cryo_status cryo_read(cryo_device *d, size_t offset, void *data, size_t length);
#ifdef __cplusplus
}
#endif
#endif
