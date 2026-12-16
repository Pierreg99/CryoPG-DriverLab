# Android Binder lab
Experimental read-only NDK Binder service, AIDL and Soong target. Copy this directory into an AOSP source tree, build `m cryopg-virtual-device-lab` after environment setup. Unstable AIDL is deliberately not a production VINTF HAL. Service registration is gated by target SELinux policy; no permissive mode or broad permissions. A product-specific service domain, service_contexts mapping, client allowlist, init integration, stable versioned/frozen AIDL and VINTF declarations must be reviewed together. Emulator build, registration and boundary tests remain unverified. No APK, physical hardware access or flashing provided.

## Android 12+ native smoke gate
NDK byte arrays use uint8_t on Android 12 and newer (https://source.android.com/docs/core/architecture/aidl/aidl-backends). The server and client now use that mapping. On a provisioned AOSP build, compile both targets: `m cryopg-virtual-device-lab cryopg-virtual-device-smoke`. Include the binaries in an authorized emulator image with reviewed, enforcing SELinux policy. Only after service registration, run the client in that image and require exit 0 plus CRYO_BINDER_PASS. No permissive policy, broad allow rule, adb push, flashing or privileged installation performed. Client source and build definition are not actual AOSP execution evidence.

## Wave 06 acceptance gate
On an explicitly provisioned emulator, run `python3 drivers/android/emulator_gate.py --serial emulator-5554 --fingerprint EXPECTED_BUILD_FINGERPRINT`. The gate requires Android 12+, boot completed, exact fingerprint, Enforcing SELinux and a successful installed smoke client. No install or policy change. The gate's five host-side tests use synthetic ADB receipts; they are not emulator execution. Run `python3 -m unittest discover -s drivers/android -p 'test_emulator_gate.py' -v`.

## Wave 07: shared bounds model
The Binder service now calls `read_model.h`, a pure C++17 model. The same model is tested by CMake (`ctest --test-dir build -R android_read_model --output-on-failure`). Portable model verification does not establish Binder, Soong, AOSP or emulator execution. See [Wave 07](../../docs/WAVE-07.md).
