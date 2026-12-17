# Evidence / Nachweise

**Evidence baseline / Nachweisstand:** `aae22e28b996462a66cae9cbf67f7c9deaa397c9` · [PR #14](https://github.com/Pierreg99/CryoPG-DriverLab/pull/14) · [CI 49931640408](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49931640408).

SUCCESS — 9/9 jobs; 22/22 CTests and 10,000 fuzz runs in inspected logs. New documentation revision has separate CI evidence. Release HOLD.

| Gate | State | Source / limitation |
|---|---|---|
| Historical phase ledger | Preserved | [phases.json](phases.json), 65 scoped verified |
| Prior CI | PASSED | [Run 49931640408](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49931640408), only baseline SHA |
| Native platforms | NOT_RUN / BLOCKED | No WDK headers/libraries in inspected runner probe; actual AOSP/MCU pending |
| New documentation CI | NOT_RUN at authoring | Inspect PR head workflow; no inheritance of earlier green CI |
| SVG and link audit | Static review | [Documentation audit](DOCS-AUDIT.md); no browser rendering claim |
| Release | HOLD | Human review and unresolved gates |

Prior Windows and sanitizer logs show 22 CTests; sanitizer logs show 10,000 fuzz runs. This is not a native WDF build.

[Wave 15](WAVE-15.md) · [Progress](PROGRESS.md) · [Plan](PLAN.md)

## Cockpit V2 review
V1 PR #14 externally merged; [V1 CI 49938349112](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49938349112) at `36b95363280143cb08f24828742f61c702b53b4e`: queued at review; no result asserted. Current base `8281fb918f14be56196ed205c52c236bb165edcd`. [Minimal observed CI input](evidence/ci-v1.json) is a snapshot, not an authenticated receipt. New SDK accepts exact repo/SHA and preserves non-success/pending. Local eight unit tests on isolated SDK/test files passed; full checkout validation and new CI NOT_RUN at authoring. [SDK](DOCS-SDK.md).
