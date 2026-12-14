# Input & HID / Eingabe & HID

Scope: Report length and input events. Current executable: shared bounded byte-buffer profile, not a protocol implementation.

```sh
cmake -S . -B build
cmake --build build
ctest --test-dir build -R studio_hid --output-on-failure
```

Exercise: inspect capacity and alignment, attempt out-of-range I/O, inject a fault and reset. Native subsystem behavior, timing and hardware compatibility remain platform-gated.
