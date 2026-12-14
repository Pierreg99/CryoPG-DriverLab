#include "cryo/models.h"
#include <string.h>
const uint8_t cryo_usb_device_descriptor[18]={18,1,0,2,0,0,0,64,0,0,0,0,0,1,0,0,0,1}; /* fictional descriptor, not for enumeration */
int cryo_usb_validate(const uint8_t*p,size_t n,size_t *count){
 if(!p||!count||n<2)return MODEL_BAD;
 size_t i=0,k=0;while(i<n){if(n-i<2||p[i]<2||p[i]>n-i)return MODEL_BAD;
 if((p[i+1]==1&&p[i]!=18)||(p[i+1]==2&&p[i]!=9))return MODEL_BAD;
 i+=p[i];++k;}*count=k;return MODEL_OK;
}
int cryo_bar_write(cryo_bar*b,size_t o,uint32_t v){if(!b||o%4||o>sizeof(b->bytes)-4)return MODEL_BAD;for(unsigned i=0;i<4;i++)b->bytes[o+i]=(uint8_t)(v>>(i*8));return 0;}
int cryo_bar_read(const cryo_bar*b,size_t o,uint32_t*v){if(!b||!v||o%4||o>sizeof(b->bytes)-4)return MODEL_BAD;*v=0;for(unsigned i=0;i<4;i++)*v|=(uint32_t)b->bytes[o+i]<<(i*8);return 0;}
int cryo_hid_boot_keyboard(const uint8_t*p,size_t n,uint8_t*m,uint8_t keys[6]){if(!p||n!=8||!m||!keys||p[1]!=0)return MODEL_BAD;for(size_t i=2;i<8;i++)if(p[i]>=1&&p[i]<=3)return MODEL_BAD;*m=p[0];memmove(keys,p+2,6);return 0;}
int cryo_bus_ticks(uint64_t bytes,uint32_t rate,uint64_t*ticks){if(!rate||!ticks||bytes>UINT64_MAX/8)return MODEL_BAD;uint64_t bits=bytes*8;*ticks=bits/rate+(bits%rate!=0);return 0;}
int cryo_i2c_transfer(cryo_i2c*d,uint8_t addr,size_t o,uint8_t*p,size_t n,int wr){if(!d||addr!=0x42||!p||!n||o>sizeof(d->regs)||n>sizeof(d->regs)-o||(wr!=0&&wr!=1))return MODEL_BAD;if(wr)memmove(d->regs+o,p,n);else memmove(p,d->regs+o,n);return 0;}
int cryo_spi_exchange(const uint8_t*tx,uint8_t*rx,size_t n){if(!tx||!rx||!n||n>256)return MODEL_BAD;memmove(rx,tx,n);return 0;}
static int ring_valid(const cryo_ring*r){return r&&r->head<256&&r->count<=256;}
int cryo_ring_push(cryo_ring*r,const uint8_t*p,size_t n){if(!ring_valid(r)||!p||!n)return MODEL_BAD;if(n>256-r->count)return MODEL_FULL;for(size_t i=0;i<n;i++)r->bytes[(r->head+r->count+i)%256]=p[i];r->count+=n;return 0;}
int cryo_ring_pop(cryo_ring*r,uint8_t*p,size_t n){if(!ring_valid(r)||!p||!n)return MODEL_BAD;if(n>r->count)return MODEL_EMPTY;for(size_t i=0;i<n;i++)p[i]=r->bytes[(r->head+i)%256];r->head=(r->head+n)%256;r->count-=n;return 0;}
int cryo_uart_send(cryo_ring*r,uint8_t v){return cryo_ring_push(r,&v,1);}
int cryo_uart_recv(cryo_ring*r,uint8_t*v){return cryo_ring_pop(r,v,1);}
int cryo_pcm_push(cryo_ring*r,const uint8_t*p,size_t n){return n%4?MODEL_BAD:cryo_ring_push(r,p,n);}
int cryo_pcm_pop(cryo_ring*r,uint8_t*p,size_t n){return n%4?MODEL_BAD:cryo_ring_pop(r,p,n);}
int cryo_pixel(cryo_framebuffer*f,size_t x,size_t y,uint32_t rgba){if(!f||x>=64||y>=64)return MODEL_BAD;f->pixels[y*64+x]=rgba;return 0;}
int cryo_block_submit(cryo_block_queue*q,cryo_block_request r){if(!q||q->head>=8||q->count>8||r.lba>=1024||r.write>1)return MODEL_BAD;if(q->count==8)return MODEL_FULL;q->entries[(q->head+q->count)%8]=r;++q->count;return 0;}
int cryo_block_next(cryo_block_queue*q,cryo_block_request*r){if(!q||!r||q->head>=8||q->count>8)return MODEL_BAD;if(!q->count)return MODEL_EMPTY;*r=q->entries[q->head];q->head=(q->head+1)%8;--q->count;return 0;}
int cryo_packet_send(cryo_packet_queue*q,const uint8_t*p,size_t n){if(!q||!p||!n||n>1536||q->head>=4||q->count>4)return MODEL_BAD;if(q->count==4)return MODEL_FULL;cryo_packet*s=&q->entries[(q->head+q->count)%4];memmove(s->bytes,p,n);s->length=n;++q->count;return 0;}
int cryo_packet_recv(cryo_packet_queue*q,uint8_t*p,size_t cap,size_t*n){if(!q||!p||!n||q->head>=4||q->count>4)return MODEL_BAD;if(!q->count)return MODEL_EMPTY;cryo_packet*s=&q->entries[q->head];if(!s->length||s->length>1536||s->length>cap)return MODEL_BAD;memmove(p,s->bytes,s->length);*n=s->length;q->head=(q->head+1)%4;--q->count;return 0;}
