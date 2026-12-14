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
