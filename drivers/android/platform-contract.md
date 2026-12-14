# Stable HAL migration checklist
- Freeze a VINTF-stable AIDL interface and pin its version; migrate service instance and client contract together.
- Add a dedicated service SELinux type/domain and explicit client lookup permission; verify with enforcing policy. Do not copy generic allow rules.
- Generate product-specific init and VINTF manifest fragments after selecting partition and version; validate with checkvintf.
- On a disposable emulator verify registration, capacity, zero-length and invalid reads, client denial, process death and restart. Record build fingerprint, exact commit and test output.
Status: not implemented for a concrete product; no emulator or hardware claim.
