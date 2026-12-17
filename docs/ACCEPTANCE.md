# Acceptance record / Abnahmeprotokoll

Date: 2026-12-14. Reviewed code revision: `38562cb47f37cd71497a338ce72e97e87dada115` (PR #2, subsequently merged). Evidence: [PR Actions run 49394496183](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183). Results are scoped to this revision and the reported CI environment, not the new fix commit.

| Job | Observed result | Evidence |
| --- | --- | --- |
| Native Linux | PASS | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027294241) |
| Native Windows (portable SDK only) | PASS | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027294516) |
| Native macOS | NOT_RUN at review | queued |
| Rust | PASS | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027294221) |
| Studio and docs | PASS | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027294469) |
| Kernel build and modinfo | PASS | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027293616), vermagic 7.0.0-1020-azure |
| ASan/UBSan and fuzz | PASS | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027294364), 17 CTests and 10,000 fuzz iterations |
| Browser | PASS | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027294407) |
| QEMU | FAIL | [job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49394496183/job/152027294356), illegal instruction in BusyBox init; no guest PASS marker |

## Seventeen outstanding phases from previous delivery

| Phase | Acceptance decision | Evidence or blocker |
| --- | --- | --- |
| 26 | PASS at reviewed SHA | kernel compile job above |
| 28 | FAIL at reviewed SHA, fix pending | kernel boots but init crashes; select TCG max CPU |
| 29 | BLOCKED | no successful guest read marker |
| 30 | BLOCKED | no successful guest unload marker |
| 39 | NOT_RUN | WDK toolchain/build not established; Windows SDK test is not WDK |
| 40 | BLOCKED | signed package and disposable Windows test VM not established |
| 45 | BLOCKED | concrete Android product, partition, frozen stable interface and enforcing policy needed |
| 46 | NOT_RUN | matching AOSP image and emulator not established |
| 50 | NOT_RUN | target MCU board and toolchain not available |
| 60 | NOT_RUN | actual USB/PCIe/etc. devices and test fixtures not available |
| 70 | NOT_RUN | physical devices and calibrated benchmark environment not available |
| 90 | BLOCKED | software review performed, physical hardware security review not run |
| 96 | FAIL at reviewed SHA | QEMU failure and incomplete matrix |
| 97 | BLOCKED | no approved release |
| 98 | BLOCKED | authorized signing identity and audited signing pipeline absent |
| 99 | BLOCKED | platform evidence incomplete |
| 100 | REVIEWED / HOLD | acceptance review performed; release rejected pending evidence |

Phase 27 (already implemented): PASS at reviewed SHA, modinfo metadata checked.
No hardware driver installation, signing, production release, or bypass of signing policy was performed.
The fix changes only the guest harness and evidence documentation. It selects a modern emulated CPU, disables virtual networking explicitly, and fails fast on guest mount errors. Re-run the entire CI matrix against the new commit before updating acceptance. Rollback: revert the fix commit; do not treat the original QEMU failure as passed.

DE: Freigabe zurückgestellt. Die Windows- und Android-Referenzen benötigen native Toolchains, physische Tests erfordern reale Zielgeräte. Alle Nachweise beziehen sich auf die oben genannte Revision. Keine Produktivinstallation oder Signatur behauptet.

## Wave 04: superseding evidence at fd5f72a5f455725aa39ecafdb4cd879542f949ac
[Main CI run 49395337419](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49395337419) completed successfully, all nine jobs. [QEMU job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49395337419/job/152030259529) log contains CRYO_QEMU_PASS. Init checks mount, insmod, exact read, rmmod and absent device node. This is a RAM-only disposable guest, not a persistent VM snapshot. [Sanitizer job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49395337419/job/152030259416) log reports 17 CTests passed and 10,000 fuzz runs. Remaining job conclusions (native Linux/Windows/macOS, Rust, docs, kernel metadata and browser) are success. Historical failed/cancelled runs remain historical evidence, not current failures.

- Phase 11: native SDK ABI exercised; verified at the above SHA within simulation/CI scope.
- Phase 14: all 12 profiles exercised; verified at the above SHA within simulation/CI scope.
- Phase 15: SDK initialization tests; verified at the above SHA within simulation/CI scope.
- Phase 16: state transition tests; verified at the above SHA within simulation/CI scope.
- Phase 17: bounded read tests; verified at the above SHA within simulation/CI scope.
- Phase 18: bounded write tests; verified at the above SHA within simulation/CI scope.
- Phase 19: fault tests; verified at the above SHA within simulation/CI scope.
- Phase 20: reset tests; verified at the above SHA within simulation/CI scope.
- Phase 21: guest virtual miscdevice; verified at the above SHA within simulation/CI scope.
- Phase 22: guest read exact message; verified at the above SHA within simulation/CI scope.
- Phase 23: guest load and unload; verified at the above SHA within simulation/CI scope.
- Phase 24: kernel build; verified at the above SHA within simulation/CI scope.
- Phase 26: kernel compile; verified at the above SHA within simulation/CI scope.
- Phase 27: modinfo; verified at the above SHA within simulation/CI scope.
- Phase 28: ephemeral RAM QEMU guest boot (no persistent snapshot); verified at the above SHA within simulation/CI scope.
- Phase 29: guest exact read; verified at the above SHA within simulation/CI scope.
- Phase 30: guest unload and device removal; verified at the above SHA within simulation/CI scope.
- Phase 47: GPIO model; verified at the above SHA within simulation/CI scope.
- Phase 48: GPIO tests; verified at the above SHA within simulation/CI scope.
- Phase 49: I2C/SPI/UART model tests; verified at the above SHA within simulation/CI scope.
- Phase 55: USB descriptor validation; verified at the above SHA within simulation/CI scope.
- Phase 56: BAR model; verified at the above SHA within simulation/CI scope.
- Phase 57: HID boot parser; verified at the above SHA within simulation/CI scope.
- Phase 58: timing model; verified at the above SHA within simulation/CI scope.
- Phase 59: 10,000 fuzz iterations; verified at the above SHA within simulation/CI scope.
- Phase 65: framebuffer tests; verified at the above SHA within simulation/CI scope.
- Phase 66: block queue tests; verified at the above SHA within simulation/CI scope.
- Phase 67: packet queue tests; verified at the above SHA within simulation/CI scope.
- Phase 68: PCM ring tests; verified at the above SHA within simulation/CI scope.
- Phase 69: virtual benchmark smoke; verified at the above SHA within simulation/CI scope.
- Phase 73: profile roundtrips; verified at the above SHA within simulation/CI scope.
- Phase 74: cargo test; verified at the above SHA within simulation/CI scope.
- Phase 75: Rust bounds; verified at the above SHA within simulation/CI scope.
- Phase 76: Rust recovery; verified at the above SHA within simulation/CI scope.
- Phase 79: Node model tests; verified at the above SHA within simulation/CI scope.
- Phase 80: headless browser label/focus/interactions only; verified at the above SHA within simulation/CI scope.
- Phase 81: all profile tests; verified at the above SHA within simulation/CI scope.
- Phase 82: overflow tests; verified at the above SHA within simulation/CI scope.
- Phase 83: alignment tests; verified at the above SHA within simulation/CI scope.
- Phase 84: invalid states; verified at the above SHA within simulation/CI scope.
- Phase 85: fault recovery; verified at the above SHA within simulation/CI scope.
- Phase 86: native three OS CI; verified at the above SHA within simulation/CI scope.
- Phase 87: Rust CI; verified at the above SHA within simulation/CI scope.
- Phase 88: kernel job; verified at the above SHA within simulation/CI scope.
- Phase 89: sanitizer CI; verified at the above SHA within simulation/CI scope.
- Phase 95: repository validator; verified at the above SHA within simulation/CI scope.
- Phase 96: all nine CI jobs; verified at the above SHA within simulation/CI scope.

## Remaining gates
- 39: Compile WDK project — BLOCKED / NOT_RUN.
- 40: Verify signed VM install — BLOCKED / NOT_RUN.
- 45: Add SELinux/VINTF — BLOCKED / NOT_RUN.
- 46: Test on emulator — BLOCKED / NOT_RUN.
- 50: Validate MCU board — BLOCKED / NOT_RUN.
- 60: Validate real hardware — BLOCKED / NOT_RUN.
- 70: Benchmark actual devices — BLOCKED / NOT_RUN.
- 90: Run hardware security review — BLOCKED / NOT_RUN.
- 97: Publish reviewed release — BLOCKED / NOT_RUN.
- 98: Sign driver packages — BLOCKED / NOT_RUN.
- 99: Complete platform evidence — BLOCKED / NOT_RUN.
- 100: Release acceptance review — BLOCKED / NOT_RUN.
Windows WDK and Android AOSP targets require provisioned compatible environments; actual device tests need named physical boards. No signing key or authorized release. New documentation revision must pass its own CI. Release decision HOLD.


## Wave 05
PR #4 CI 49718771827: all nine jobs succeeded at the PR head. Native WDK and Android gates extended; no new native execution claimed. See [Wave 05](WAVE-05.md).

## Wave 06: additional scoped acceptance
PR #5 [run 49719409461](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49719409461) succeeded 9/9 at 620a05d9ec76cb0af69dd6a1b7091af9fdeecb3b. [Native Ubuntu job](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49719409461/job/153159027725) logs: 17/17 CTests passed, including named studio profiles. [QEMU](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49719409461/job/153159027748): CRYO_QEMU_PASS. [Sanitizers](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49719409461/job/153159027712): 17 CTests and 10,000 fuzz runs. [Structure](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49719409461/job/153159027759): validated 100 phases, 12 labs, 12 agents and 12 SVGs.
- Phase 6: CMake configure, build and 17 CTests (portable or structure scope; not a native driver).
- Phase 12: SDK state transition checks in tests/test_driver.c (portable or structure scope; not a native driver).
- Phase 13: SDK status assertions: INVALID, STATE, RANGE, IO, OK (portable or structure scope; not a native driver).
- Phase 51: studio_usb + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 52: studio_pcie + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 53: studio_hid + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 54: studio_wireless + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 61: studio_gpu + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 62: studio_storage + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 63: studio_network + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 64: studio_audio + SDK profile roundtrip (portable or structure scope; not a native driver).
- Phase 71: 12 C++ CLI simulation tests and reject_unknown (portable or structure scope; not a native driver).
- Phase 91: 12 SVG files parsed by repository validator (portable or structure scope; not a native driver).
- Phase 94: 100 consecutive phase IDs checked by repository validator (portable or structure scope; not a native driver).
The 47 previous scoped acceptances are preserved. [Wave 06](WAVE-06.md) records new gates. No WDK, AOSP or physical hardware acceptance claimed.

## Wave 07 additional scoped acceptance
At PR #6 head 6d2eb98ab5a7bcc6aa6b853b415cdf06cb118ace, [run 49720483844](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49720483844) browser job succeeded and [studio-and-docs](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49720483844/job/153162586618) logs confirmed all five mock ADB gate tests passed. At initial review five jobs succeeded, four queued/running. Do not equate this snapshot with complete CI. 
- Phase 77: successful headless browser job 153162586078; existing fixture exercises start, I/O, fault, reset
- Phase 78: browser fixture label, 12 options, aria-live and focus checks; not full WCAG audit
All 61 earlier acceptances preserved. [Wave 07](WAVE-07.md) records local new portable C++ test evidence; native gates remain open.

## Wave 08 regression evidence
PR #7 CI [49721090857](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49721090857) passed all nine jobs at 52a28b0ca2c753fd930aba55404be741588569e3. Ubuntu native job 153164573168: 18/18 CTests including android_read_model. Sanitizers job 153164573101: 18/18 and 10,000 fuzz runs. QEMU job 153164572765: CRYO_QEMU_PASS. Studio/docs job 153164573152: repository structure and five emulator-gate tests. All 63 prior scoped acceptances preserved. [Wave 08](WAVE-08.md) documents new AOSP preflight; no native gate promoted.

## Wave 09 regression evidence
PR #8 CI [49723759239](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49723759239) passed all nine jobs at 3e58fc4c6e704c3a3fdac09e9d692e3d2dfa4016. Native Ubuntu job 153173289553: 18/18 CTests. Sanitizers job 153173289475: 18/18 and 10,000 fuzz runs. QEMU job 153173289545: CRYO_QEMU_PASS. Studio/docs job 153173289537: repository structure, five emulator-gate and four AOSP-preflight tests. All 63 prior scoped acceptances preserved. [Wave 09](WAVE-09.md) records two reproduced evidence-gate defects and their local fixes. No native gate promoted.

## Wave 10 regression evidence
PR #9 CI [49725636787](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49725636787) passed all nine jobs at 29d93ba3aa8474bc272e4bbb96e652a58844cac8. Ubuntu native job 153179351198 and sanitizer job 153179351148: 18/18 CTests; sanitizer 10,000 fuzz runs. QEMU job 153179351302: CRYO_QEMU_PASS. Studio/docs 153179351035: structure validated and 5 emulator + 4 preflight + 3 artifact tests. All 63 prior scoped acceptances preserved. [Wave 10](WAVE-10.md) records new hash-gate tests and WDK inventory diagnostic. No native gate promoted.

## Wave 11 regression evidence
PR #10 [CI 49726491926](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49726491926) at eabba2c35f88a01cfa48f8e39046fff5f17824fc: all nine jobs succeeded. Windows job 153182153191: 18/18 CTests and WDK inventory (no kernel headers found, MSBuild not on PATH, Visual Studio 18.12.12412.261). Sanitizer job 153182153125: 18/18 and 10k fuzz runs. QEMU job 153182153236: CRYO_QEMU_PASS. Studio/docs 153182153808: validated structure and 16 gate tests. All 63 prior scoped acceptances preserved. [Wave 11](WAVE-11.md) documents four new local PE tests and a cross-linked native-subsystem fixture, not a WDK driver.

## Wave 12 regression evidence
PR #11 [CI 49727459024](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49727459024) at abfcd5baefc1bec6ab4a6c756e0667a9d87566a3: 9/9 successful. Windows job 153185305976: 18/18 CTests and WDK inventory: no headers or x64 kernel libs at scanned path, MSBuild off PATH but found through vswhere. Sanitizer job 153185306005: 18/18 and 10,000 fuzz runs. QEMU job 153185306026: CRYO_QEMU_PASS. Studio/docs job 153185306016: structure and 20 gate tests. All 63 prior scoped acceptances preserved. [Wave 12](WAVE-12.md) records new portable Windows payload checks; WDF/native acceptance remains pending.

## Wave 13 regression evidence
PR #12 [CI 49728905218](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49728905218) at 4731d98a17bf8364fafd60f26aeb15e67ba7856c: 9/9 successful. Windows 153190029802 and sanitizer 153190030001: 19/19 CTests, including windows_read_payload; 10,000 fuzz runs. Studio/docs 153190029870: 20 Python gate tests. QEMU 153190030034: CRYO_QEMU_PASS. Windows probe again found MSBuild via vswhere but zero kernel header/library versions. Phase 72 scoped local CLI catalog acceptance at 4731d98a17bf8364fafd60f26aeb15e67ba7856c: exact base CLI and C driver compiled locally, --list returned 12 profiles; listing byte-identical to candidate checked against expected catalog. 63 previous scoped acceptances preserved. [Wave 13](WAVE-13.md) records new full-capacity CLI regression. No native WDK/device acceptance.

## Wave 14 regression evidence
PR #12 CI 49736416644 at 4fbec940d5be658f219167663e9538f6d55ba455: all nine jobs succeeded; Windows 153214470537 and sanitizer 153214470551 show 20/20 CTests including CLI catalog; 10,000 fuzz runs; QEMU 153214470489 PASS; 20 Python gate tests. WDK probe found MSBuild via vswhere and no kernel headers/libs at scanned location. Phase 2 accepted for observed prior branch/PR workflow only. 64 prior scoped acceptances preserved. [Wave 14](WAVE-14.md) records new focused portable test; native WDF deny callbacks are NOT_RUN.

## Wave 15 regression evidence
PR #13 CI 49737671203 at 432afff4873e3c6d2c8f38ed15b57feb9e50a3c6: all nine jobs succeeded; Windows 153218571215 and sanitizer 153218571445 logs show 21/21 CTests including sdk_failure_atomicity; 10,000 fuzz runs; QEMU 153218571217 PASS; 20 Python gate tests. MSBuild discoverable via vswhere, no WDK headers or x64 kernel libraries at probed path. 65 prior scoped acceptances preserved. [Wave 15](WAVE-15.md) records new focused GPIO tests; no board acceptance.
