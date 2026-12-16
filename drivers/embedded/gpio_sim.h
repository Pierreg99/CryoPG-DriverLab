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
/* Unconfigured pins are inputs. Switching to input clears the latched value. */
static inline int cryo_gpio_configure_input(cryo_gpio *g,unsigned pin) {
    if (!g || pin>=32) return -1;
    uint32_t mask=UINT32_C(1)<<pin;
    g->outputs &= ~mask; g->values &= ~mask; return 0;
}
/* Inject a simulated external level only on an input pin. */
static inline int cryo_gpio_drive_input(cryo_gpio *g,unsigned pin,int value) {
    if (!g || pin>=32 || (value!=0 && value!=1)) return -1;
    uint32_t mask=UINT32_C(1)<<pin;
    if(g->outputs&mask) return -1;
    if(value) g->values|=mask; else g->values&=~mask; return 0;
}
static inline int cryo_gpio_read(const cryo_gpio *g,unsigned pin,int *value) {
    if (!g || !value || pin>=32) return -1;
    *value=(g->values&(UINT32_C(1)<<pin))!=0; return 0;
}
#endif
