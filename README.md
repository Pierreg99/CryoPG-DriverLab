<div align="center">
<img src="assets/icons/kernel.svg" width="96" alt="CryoPG DriverLab">
<h1>CRYO // DRIVER LAB</h1>
<p><strong>DEVICE DRIVER ENGINEERING · C / C++ / RUST · SIMULATION FIRST</strong></p>
<a href="masterclass/de/README.md">🇩🇪 Masterclass</a> · <a href="masterclass/en/README.md">🇬🇧 Masterclass</a> · <a href="apps/driver-studio/index.html">Driver Studio source</a> · <a href="docs/ROADMAP.md">100-phase roadmap</a> · <a href="https://github.com/Pierreg99/CryoPg-DriverLab/actions">CI/CD</a>
</div>

![CRYO // DRIVER LAB — engineering cockpit](assets/cta/hero.svg)

## Delivery navigation / Projektnavigation


[![ROADMAP — 100 phases / Phasen](assets/cta/roadmap.svg)](docs/ROADMAP.md) [![PROGRESS — Evidence / Nachweise](assets/cta/progress.svg)](docs/PROGRESS.md)

[![PLAN — Next waves / Etappen](assets/cta/plan.svg)](docs/PLAN.md) [![HANDOFF — Engineering tasks](assets/cta/handoff.svg)](docs/HANDOFF.md)

[![HANDOVER — Operations / Betrieb](assets/cta/handover.svg)](docs/HANDOVER.md) [![EVIDENCE — CI / Review](assets/cta/evidence.svg)](docs/EVIDENCE.md)

[ROADMAP](docs/ROADMAP.md) · [PROGRESS](docs/PROGRESS.md) · [PLAN](docs/PLAN.md) · [HANDOFF](docs/HANDOFF.md) · [HANDOVER](docs/HANDOVER.md) · [EVIDENCE](docs/EVIDENCE.md)

**Wave 15 evidence baseline:** 65/100 scoped verifications · 23 artifacts awaiting acceptance · 12 open/platform gates. [CI evidence at recorded revision](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49931640408). Not a production completion percentage. Release HOLD.

DE: Abnahmen gelten nur für den dokumentierten Umfang und Commit. EN: Scoped acceptances are not full release approval.

> Educational foundation. Portable virtual devices, not production hardware drivers. Platform examples have separate acceptance gates.

## Engineering cockpit
| Domain | Domain | Domain |
|---|---|---|
| <img src="assets/icons/kernel.svg" width="32" alt=""> [Kernel](labs/kernel/README.md) | <img src="assets/icons/usb.svg" width="32" alt=""> [USB](labs/usb/README.md) | <img src="assets/icons/pcie.svg" width="32" alt=""> [PCIe](labs/pcie/README.md) |
| <img src="assets/icons/gpu.svg" width="32" alt=""> [GPU & Display](labs/gpu/README.md) | <img src="assets/icons/storage.svg" width="32" alt=""> [Storage](labs/storage/README.md) | <img src="assets/icons/network.svg" width="32" alt=""> [Networking](labs/network/README.md) |
| <img src="assets/icons/wireless.svg" width="32" alt=""> [Wireless](labs/wireless/README.md) | <img src="assets/icons/audio.svg" width="32" alt=""> [Audio](labs/audio/README.md) | <img src="assets/icons/hid.svg" width="32" alt=""> [Input & HID](labs/hid/README.md) |
| <img src="assets/icons/embedded.svg" width="32" alt=""> [Embedded](labs/embedded/README.md) | <img src="assets/icons/android.svg" width="32" alt=""> [Android](labs/android/README.md) | <img src="assets/icons/virtual.svg" width="32" alt=""> [Virtual & Security](labs/virtual/README.md) |

## Quickstart
```sh
cmake -S . -B build
cmake --build build --config Debug
ctest --test-dir build -C Debug --output-on-failure
cargo test --manifest-path rust/Cargo.toml
node tests/studio.test.cjs
python3 tools/check_repo.py
```

Run `build/driver-studio --simulate usb` (adjust executable path for multi-config generators). Open `apps/driver-studio/index.html` locally for the offline UI; GitHub does not execute this HTML in the source viewer.

## Evidence & boundaries
C SDK: 12 bounded virtual profiles; C++ CLI; safe Rust model; browser simulator. Linux: read-only virtual kernel module source. Windows: KMDF project and INF, UMDF reference source (WDK unverified). Android: experimental AIDL Binder service (AOSP unverified). Embedded: GPIO and portable I2C/SPI/UART models. Actual protocol stacks, driver installation, signing, hardware compatibility and release approval are not claimed. See [security](SECURITY.md), [agents](AGENTS.md), and [phase ledger](docs/phases.json). SDK state is single-owner; callers must serialize access. No real hardware I/O.


## Platform expansion
[Subsystem models](include/cryo/models.h) · [QEMU guest](simulation/qemu/README.md) · [Windows WDK](drivers/windows/README.md) · [Android Binder](drivers/android/README.md) · [Security review](docs/SECURITY-REVIEW.md) · [Platform guide DE/EN](docs/PLATFORM-EXPANSION.md)

[Acceptance record / Abnahmeprotokoll](docs/ACCEPTANCE.md)

## Wave 12
[Windows read-path evidence and remaining gates](docs/WAVE-12.md). Portable KMDF/UMDF payload regression; native WDK still required.

## Wave 13
[Full-capacity CLI catalog and simulation evidence](docs/WAVE-13.md). All twelve virtual profiles roundtrip their full buffer; not real hardware.

## Wave 15
[Bidirectional GPIO simulation and platform evidence](docs/WAVE-15.md).

## Documentation SDK / Cockpit V2
[SDK & reproducible commands](docs/DOCS-SDK.md) · [Generated progress](docs/PROGRESS.generated.md) · [Changelog](CHANGELOG.md). Offline, standard library only; CI import never grants approval.

## Documentation Cockpit V3
![Generated phase progress](docs/generated/progress.svg)

[Generated roadmap](docs/generated/ROADMAP.generated.md) · [Plugin DAG](docs/generated/plugins.svg) · [SDK v3 & signed evidence guide](docs/DOCS-V3.md). Signatures never authorize release.
