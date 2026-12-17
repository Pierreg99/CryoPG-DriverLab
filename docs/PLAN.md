# Plan / Umsetzungsplan

**Evidence baseline / Nachweisstand:** `aae22e28b996462a66cae9cbf67f7c9deaa397c9` · [PR #14](https://github.com/Pierreg99/CryoPG-DriverLab/pull/14) · [CI 49931640408](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49931640408).

SUCCESS — 9/9 jobs; 22/22 CTests and 10,000 fuzz runs in inspected logs. New documentation revision has separate CI evidence. Release HOLD.

| Priority | Workstream | Relevant phase IDs | Acceptance / Abnahme |
|---|---|---|---|
| P0 | Regression & WDK inventory | 25, 34–40 | Reproduce CMake/Rust/JS and kernel CI; confirm matching WDK toolset; build exact source and record artifacts. Signed disposable VM only after authorization. |
| P1 | Android platform | 41–46 | Review AIDL/Soong and product-specific SELinux/VINTF, then build in authorized AOSP and run emulator smoke with provenance. |
| P2 | Hardware/security | 50, 60, 70, 90 | Review actual hardware test plan, approved lab device and safety limits; collect reproducible results; no host driver loading or unauthorized I/O. |
| P3 | Documentation & release | 1, 3–5, 7–10, 31–33, 92–93, 97–100 | Review existing artifacts and guides, then sign/review release only with independent platform evidence and human approval. |

Dependencies: P0 before platform acceptance; P1/P2 only with available authorized environments; P3 release only after all mandatory gates. Phase IDs are planning references, not new completions. All remaining entries are listed in [Progress](PROGRESS.md).

Owner: project maintainer; Astra prepares bounded reviewable changes. At most two development tasks across both projects; one atomic commit per coherent slice; no automatic merge, publishing, spending or privilege escalation. DE: Erst Regression, dann Plattformnachweise, dann Freigabe. EN: Regression first, then platform evidence, then approval.

[Handoff](HANDOFF.md) · [Handover](HANDOVER.md)

## Documentation V2 maintenance gate
After changing phases.json regenerate the derived progress view, run SDK tests and validate the checkout. Review CI on the exact new SHA; do not infer acceptance from the generated table. [SDK](DOCS-SDK.md).

## V3 maintenance
Run `python tools/docs_v3.py check` and focused V2/V3 tests; review generated changes, signed evidence and unresolved platform gates. Never store private keys or treat a signed packet as release approval. [V3 guide](DOCS-V3.md).
