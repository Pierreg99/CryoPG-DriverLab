# Embedded reference
GPIO register-bank simulator with 32-bit mask checks; no physical MMIO. I2C, SPI, UART and MCU board support require separate hardware contracts and validation.

## Wave 15: bidirectional GPIO model
Zero-initialized pins are simulated inputs. `cryo_gpio_configure_input` switches direction to input and clears the latched value. `cryo_gpio_drive_input` injects only binary levels on inputs; output writes use the existing API, and output configuration retains the current level. `cryo_gpio_read` observes the current bit for either direction. Same two-field structure; no actual register mapping, electrical timing, interrupts, pin pull modes or hardware I/O. Single-owner memory model; external synchronization required. Local tests exercise all 32 pins and invalid arguments. Actual MCU board acceptance remains pending.
