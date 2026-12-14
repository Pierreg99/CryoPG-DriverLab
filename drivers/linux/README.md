# Linux kernel example
Build with matching kernel headers: `make -C drivers/linux`.
Read-only virtual misc device; no real hardware or arbitrary kernel memory access.
Loading, unloading, signing and runtime tests are restricted to a disposable snapshot VM with explicit operator approval. Build and runtime verification are separate gates.
