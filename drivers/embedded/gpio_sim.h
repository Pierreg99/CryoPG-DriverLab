#ifndef CRYO_GPIO_SIM_H
#define CRYO_GPIO_SIM_H
#include <stdint.h>
typedef struct { uint32_t outputs; uint32_t values; } cryo_gpio;
static inline int cryo_gpio_configure(cryo_gpio *g,unsigned pin) {
    if (!g || pin>=32) return -1;
    g->outputs |= UINT32_C(1)<<pin; return 0;
}
static inline int cryo_gpio_write(cryo_gpio *g,unsigned pin,int value) {
    if (!g || pin>=32 || !(g->outputs&(UINT32_C(1)<<pin))) return -1;
    uint32_t mask=UINT32_C(1)<<pin;
    if(value) g->values|=mask; else g->values&=~mask; return 0;
}
#endif
