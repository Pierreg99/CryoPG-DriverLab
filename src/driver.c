#include "cryo/driver.h"
#include <string.h>
static const cryo_profile profiles[CRYO_PROFILE_COUNT] = {
    {"kernel", 256, 1},
    {"usb", 64, 1},
    {"pcie", 256, 4},
    {"gpu", 4096, 4},
    {"storage", 4096, 512},
    {"network", 1536, 1},
    {"wireless", 256, 1},
    {"audio", 1024, 4},
    {"hid", 64, 1},
    {"embedded", 128, 1},
    {"android", 256, 1},
    {"virtual", 256, 1}
};
const cryo_profile *cryo_get_profile(size_t i) { return i<CRYO_PROFILE_COUNT ? &profiles[i] : NULL; }
cryo_status cryo_init(cryo_device *d,size_t i) {
    if (!d || !cryo_get_profile(i)) return CRYO_INVALID;
    memset(d,0,sizeof(*d)); d->profile=i; d->state=CRYO_READY; return CRYO_OK;
}
static cryo_status transition(cryo_device *d,cryo_state from,cryo_state to) {
    if (!d) return CRYO_INVALID;
    if (d->state!=from) { ++d->errors; return CRYO_STATE; }
    d->state=to; return CRYO_OK;
}
cryo_status cryo_start(cryo_device *d) { return transition(d,CRYO_READY,CRYO_ACTIVE); }
cryo_status cryo_stop(cryo_device *d) { return transition(d,CRYO_ACTIVE,CRYO_READY); }
cryo_status cryo_fault(cryo_device *d) { return transition(d,CRYO_ACTIVE,CRYO_FAULT); }
cryo_status cryo_reset(cryo_device *d) {
    if (!d || !cryo_get_profile(d->profile)) return CRYO_INVALID;
    if (d->state!=CRYO_FAULT && d->state!=CRYO_READY) { ++d->errors; return CRYO_STATE; }
    return cryo_init(d,d->profile);
}
static cryo_status check(cryo_device *d,size_t o,const void *p,size_t n) {
    if (!d || !p || !n) return CRYO_INVALID;
    if (d->state!=CRYO_ACTIVE) { ++d->errors; return d->state==CRYO_FAULT ? CRYO_IO : CRYO_STATE; }
    const cryo_profile *f=cryo_get_profile(d->profile);
    if (!f || o>f->capacity || n>f->capacity-o || o%f->alignment || n%f->alignment) {
        ++d->errors; return CRYO_RANGE;
    }
    ++d->operations; return CRYO_OK;
}
cryo_status cryo_write(cryo_device *d,size_t o,const void *p,size_t n) {
    cryo_status s=check(d,o,p,n); if(s==CRYO_OK) memmove(d->bytes+o,p,n); return s;
}
cryo_status cryo_read(cryo_device *d,size_t o,void *p,size_t n) {
    cryo_status s=check(d,o,p,n); if(s==CRYO_OK) memmove(p,d->bytes+o,n); return s;
}
