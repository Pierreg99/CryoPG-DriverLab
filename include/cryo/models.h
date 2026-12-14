#ifndef CRYO_MODELS_H
#define CRYO_MODELS_H
#include <stddef.h>
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
enum { MODEL_OK=0, MODEL_BAD=-1, MODEL_FULL=-2, MODEL_EMPTY=-3 };
typedef struct { uint8_t bytes[256]; } cryo_bar;
int cryo_bar_write(cryo_bar*,size_t,uint32_t);
int cryo_bar_read(const cryo_bar*,size_t,uint32_t*);
int cryo_usb_validate(const uint8_t*,size_t,size_t*);
extern const uint8_t cryo_usb_device_descriptor[18];
int cryo_hid_boot_keyboard(const uint8_t*,size_t,uint8_t*,uint8_t[6]);
int cryo_bus_ticks(uint64_t bytes,uint32_t bits_per_tick,uint64_t *ticks);
typedef struct { uint8_t regs[128]; } cryo_i2c;
int cryo_i2c_transfer(cryo_i2c*,uint8_t address,size_t offset,uint8_t*,size_t,int write);
int cryo_spi_exchange(const uint8_t*,uint8_t*,size_t);
typedef struct { uint8_t bytes[256]; size_t head,count; } cryo_ring;
int cryo_ring_push(cryo_ring*,const uint8_t*,size_t);
int cryo_ring_pop(cryo_ring*,uint8_t*,size_t);
int cryo_uart_send(cryo_ring*,uint8_t);
int cryo_uart_recv(cryo_ring*,uint8_t*);
int cryo_pcm_push(cryo_ring*,const uint8_t*,size_t);
int cryo_pcm_pop(cryo_ring*,uint8_t*,size_t);
typedef struct { uint32_t pixels[64*64]; } cryo_framebuffer;
int cryo_pixel(cryo_framebuffer*,size_t,size_t,uint32_t);
typedef struct { uint32_t lba; uint8_t write; } cryo_block_request;
typedef struct { cryo_block_request entries[8]; size_t head,count; } cryo_block_queue;
int cryo_block_submit(cryo_block_queue*,cryo_block_request);
int cryo_block_next(cryo_block_queue*,cryo_block_request*);
typedef struct { uint8_t bytes[1536]; size_t length; } cryo_packet;
typedef struct { cryo_packet entries[4]; size_t head,count; } cryo_packet_queue;
int cryo_packet_send(cryo_packet_queue*,const uint8_t*,size_t);
int cryo_packet_recv(cryo_packet_queue*,uint8_t*,size_t,size_t*);
#ifdef __cplusplus
}
#endif
#endif
