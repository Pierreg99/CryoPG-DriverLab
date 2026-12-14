#include "../drivers/embedded/gpio_sim.h"
int main(void) {
    cryo_gpio g={0};
    if(cryo_gpio_write(&g,31,1)!=-1 || cryo_gpio_configure(&g,32)!=-1) return 1;
    if(cryo_gpio_configure(&g,31) || cryo_gpio_write(&g,31,1) || g.values!=UINT32_C(0x80000000)) return 2;
    if(cryo_gpio_write(&g,31,0) || g.values) return 3;
    return 0;
}
