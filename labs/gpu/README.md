# GPU & Display / GPU & Anzeige

Scope: Framebuffer geometry and display state. Current executable: shared bounded byte-buffer profile, not a protocol implementation.

```sh
cmake -S . -B build
cmake --build build
ctest --test-dir build -R studio_gpu --output-on-failure
```

Exercise: inspect capacity and alignment, attempt out-of-range I/O, inject a fault and reset. Native subsystem behavior, timing and hardware compatibility remain platform-gated.
