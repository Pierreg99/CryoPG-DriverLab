# Android / Android

Scope: HAL contract and GKI boundary. Current executable: shared bounded byte-buffer profile, not a protocol implementation.

```sh
cmake -S . -B build
cmake --build build
ctest --test-dir build -R studio_android --output-on-failure
```

Exercise: inspect capacity and alignment, attempt out-of-range I/O, inject a fault and reset. Native subsystem behavior, timing and hardware compatibility remain platform-gated.
