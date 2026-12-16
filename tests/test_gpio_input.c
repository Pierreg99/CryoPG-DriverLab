#include "../drivers/embedded/gpio_sim.h"
#include <stdio.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"line %d: %s\n",__LINE__,#x); return 1; } } while(0)
int main(void) {
    for(unsigned pin=0;pin<32;++pin) {
        cryo_gpio g={0,0}; int value=-1;
        uint32_t mask=UINT32_C(1)<<pin;
        CHECK(cryo_gpio_read(&g,pin,&value)==0 && value==0);
        CHECK(cryo_gpio_drive_input(&g,pin,1)==0 && g.values==mask && g.outputs==0);
        CHECK(cryo_gpio_write(&g,pin,0)==-1 && g.values==mask);
        CHECK(cryo_gpio_read(&g,pin,&value)==0 && value==1);
        CHECK(cryo_gpio_configure(&g,pin)==0 && g.outputs==mask);
        CHECK(cryo_gpio_drive_input(&g,pin,0)==-1 && g.values==mask);
        CHECK(cryo_gpio_write(&g,pin,0)==0 && g.values==0);
        CHECK(cryo_gpio_write(&g,pin,1)==0 && g.values==mask);
        CHECK(cryo_gpio_configure_input(&g,pin)==0 && g.outputs==0 && g.values==0);
        CHECK(cryo_gpio_drive_input(&g,pin,2)==-1 && g.values==0);
        CHECK(cryo_gpio_drive_input(&g,pin,1)==0 && g.values==mask);
        CHECK(cryo_gpio_drive_input(&g,pin,0)==0 && g.values==0);
    }
    cryo_gpio g={UINT32_C(0xaaaaaaaa),UINT32_C(0x55555555)};
    int value=7;
    CHECK(cryo_gpio_configure_input(&g,32)==-1);
    CHECK(cryo_gpio_drive_input(&g,32,1)==-1);
    CHECK(cryo_gpio_read(&g,32,&value)==-1 && value==7);
    CHECK(cryo_gpio_read(&g,0,0)==-1);
    CHECK(cryo_gpio_configure_input(0,0)==-1);
    CHECK(cryo_gpio_drive_input(0,0,1)==-1);
    CHECK(cryo_gpio_read(0,0,&value)==-1 && value==7);
    CHECK(g.outputs==UINT32_C(0xaaaaaaaa) && g.values==UINT32_C(0x55555555));
    puts("CRYO_GPIO_INPUT_PASS: 32 pins");
    return 0;
}
