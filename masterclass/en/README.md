# Driver Engineering Masterclass
Start with the portable SDK; learn device lifecycle, bounds checking, alignment, fault recovery and C ABI from the code. Run CMake and CTest, then Cargo tests and the offline Studio. Study Linux miscdevice lifecycle, Windows KMDF and the Android AIDL contract as separate reference tracks. Do not confuse byte-buffer simulation with real buses or driver compatibility.

## Kernel
[Lab](../../labs/kernel/README.md). Lifecycle, locking, character device. Exercise: run profile, document failure behavior, compare with platform requirements.

## USB
[Lab](../../labs/usb/README.md). Descriptors, enumeration, transfer simulation. Exercise: run profile, document failure behavior, compare with platform requirements.

## PCIe
[Lab](../../labs/pcie/README.md). BAR bounds and virtual register access. Exercise: run profile, document failure behavior, compare with platform requirements.

## GPU & Display
[Lab](../../labs/gpu/README.md). Framebuffer geometry and display state. Exercise: run profile, document failure behavior, compare with platform requirements.

## Storage
[Lab](../../labs/storage/README.md). Block geometry and bounded I/O. Exercise: run profile, document failure behavior, compare with platform requirements.

## Networking
[Lab](../../labs/network/README.md). Packet size and queue accounting. Exercise: run profile, document failure behavior, compare with platform requirements.

## Wireless
[Lab](../../labs/wireless/README.md). Connection state and frame limits. Exercise: run profile, document failure behavior, compare with platform requirements.

## Audio
[Lab](../../labs/audio/README.md). PCM frame accounting. Exercise: run profile, document failure behavior, compare with platform requirements.

## Input & HID
[Lab](../../labs/hid/README.md). Report length and input events. Exercise: run profile, document failure behavior, compare with platform requirements.

## Embedded
[Lab](../../labs/embedded/README.md). GPIO, I2C, SPI and UART models. Exercise: run profile, document failure behavior, compare with platform requirements.

## Android
[Lab](../../labs/android/README.md). HAL contract and GKI boundary. Exercise: run profile, document failure behavior, compare with platform requirements.

## Virtual & Security
[Lab](../../labs/virtual/README.md). Fault injection and lifecycle checks. Exercise: run profile, document failure behavior, compare with platform requirements.

## Documentation engineering lab V2
1. Run `python tools/docs_sdk.py progress` and compare the generated table with the ledger.
2. Run `python tools/docs_sdk.py validate` and `python -m unittest discover -s tests -p test_docs_sdk.py -v`.
3. In a temporary copy test a missing link, unsafe SVG and incorrect CI SHA. Expected: rejection, no ledger mutation.
4. Import the local CI sample using the [SDK guide](../../docs/DOCS-SDK.md). Imported metadata is not authenticated and does not grant approval. No network or automatic publishing.

## V3 evidence engineering
Run V2/V3 regression and packaging using the [V3 guide](../../docs/DOCS-V3.md). Test cycles and tampered evidence in a temporary copy. Use test keys only. Signed evidence does not replace actual platform tests or human approval.
