#include "cryo/models.h"
#include <stddef.h>
#include <stdint.h>
int LLVMFuzzerTestOneInput(const uint8_t *data,size_t size){size_t n=0;cryo_usb_validate(data,size,&n);uint8_t mod,keys[6];cryo_hid_boot_keyboard(data,size,&mod,keys);return 0;}
