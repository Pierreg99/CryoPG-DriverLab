#include "cryo/models.h"
#include <stdio.h>
#include <string.h>
#define C(x) do{if(!(x)){fprintf(stderr,"line %d: %s\n",__LINE__,#x);return 1;}}while(0)
int main(void){
 size_t n=0;uint8_t data[256]={0},out[256]={0};uint32_t v;uint64_t ticks;uint8_t mod,keys[6];
 C(!cryo_usb_validate(cryo_usb_device_descriptor,18,&n)&&n==1);
 C(cryo_usb_validate(cryo_usb_device_descriptor,17,&n)==MODEL_BAD);
 for(unsigned i=0;i<256;i++){data[0]=(uint8_t)i;data[1]=1;int s=cryo_usb_validate(data,2,&n);C(s==MODEL_BAD);}
 cryo_bar b={0};C(!cryo_bar_write(&b,252,0xabcdef01));C(!cryo_bar_read(&b,252,&v)&&v==0xabcdef01);C(cryo_bar_read(&b,SIZE_MAX,&v)==MODEL_BAD);
 uint8_t report[8]={2,0,4};C(!cryo_hid_boot_keyboard(report,8,&mod,keys)&&mod==2&&keys[0]==4);report[2]=1;C(cryo_hid_boot_keyboard(report,8,&mod,keys)==MODEL_BAD);C(cryo_hid_boot_keyboard(report,7,&mod,keys)==MODEL_BAD);
 C(!cryo_bus_ticks(3,5,&ticks)&&ticks==5);C(cryo_bus_ticks(UINT64_MAX,1,&ticks)==MODEL_BAD);C(cryo_bus_ticks(1,0,&ticks)==MODEL_BAD);
 cryo_i2c i={0};data[0]=42;C(!cryo_i2c_transfer(&i,0x42,127,data,1,1));C(!cryo_i2c_transfer(&i,0x42,127,out,1,0)&&out[0]==42);C(cryo_i2c_transfer(&i,0x42,127,out,2,0)==MODEL_BAD);C(!cryo_spi_exchange(data,out,256)&&!memcmp(data,out,256));
 cryo_ring r={0};C(cryo_uart_recv(&r,out)==MODEL_EMPTY);C(!cryo_ring_push(&r,data,256));C(cryo_uart_send(&r,1)==MODEL_FULL);C(!cryo_ring_pop(&r,out,255));C(!cryo_uart_send(&r,99));C(!cryo_ring_pop(&r,out,2)&&out[1]==99);C(cryo_pcm_push(&r,data,3)==MODEL_BAD);C(!cryo_pcm_push(&r,data,4));C(!cryo_pcm_pop(&r,out,4));
 cryo_framebuffer f={0};C(!cryo_pixel(&f,63,63,123)&&f.pixels[4095]==123);C(cryo_pixel(&f,64,0,1)==MODEL_BAD);
 cryo_block_queue q={0};cryo_block_request br={7,1},bo;for(int j=0;j<8;j++)C(!cryo_block_submit(&q,br));C(cryo_block_submit(&q,br)==MODEL_FULL);for(int j=0;j<8;j++)C(!cryo_block_next(&q,&bo)&&bo.lba==7);C(cryo_block_next(&q,&bo)==MODEL_EMPTY);
 cryo_packet_queue pq={0};for(int j=0;j<4;j++)C(!cryo_packet_send(&pq,data,8));C(cryo_packet_send(&pq,data,8)==MODEL_FULL);C(cryo_packet_recv(&pq,out,7,&n)==MODEL_BAD);for(int j=0;j<4;j++)C(!cryo_packet_recv(&pq,out,8,&n)&&n==8&&!memcmp(data,out,8));C(cryo_packet_recv(&pq,out,8,&n)==MODEL_EMPTY);
 puts("All subsystem models passed");return 0;
}
