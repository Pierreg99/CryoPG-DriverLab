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

## V3 baseline and focused test evidence
PR #15 externally merged. V2 CI 49940145485 at 93bf5372300fe548c7b55b6929b93d9b224716f5: run metadata queued, eight jobs successful and macOS not concluded at inspection. Actual studio-and-docs log 153925763439: eight V2 SDK tests passed, checkout validator 135 links and seven SVGs; no full CI success claim for that run. Current main 7559d01876435d7ee10e1299fac8e021131e24ad. Local Python 3.13.5 / OpenSSL 3.5.5: isolated V2+V3 SDK suite 14/14 passed including actual ephemeral Ed25519 sign/verify, artifact and signature tampering, key pin and SHA mismatch, DAG cycles, generated drift and ZIP reproducibility. Candidate blob IDs docs_v3.py 6fd920531f304d86e0b16ffc9ef8e8ffe155400f and test_docs_v3.py d69922324315761fe3c8e87e740e807ec50f713a, manifest 355c09157c785ce18eeaff1078b9bc7c13fc12b0. Two actual local SDK ZIP builds: 29109 bytes, SHA-256 5592bc2592a305728588188244df0f387bfa1a448d8f18c9dd80ccb58f70f62a; byte-identical with tested input blobs. Full product checkout/regression NOT_RUN locally; project-generated outputs prepared from actual ledger and checked by new CI gate when run. No production signature/key/approval. [V3 guide](DOCS-V3.md).
