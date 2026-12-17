# Handoff / Engineering-Übergabe

**Evidence baseline / Nachweisstand:** `aae22e28b996462a66cae9cbf67f7c9deaa397c9` · [PR #14](https://github.com/Pierreg99/CryoPG-DriverLab/pull/14) · [CI 49931640408](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49931640408).

SUCCESS — 9/9 jobs; 22/22 CTests and 10,000 fuzz runs in inspected logs. New documentation revision has separate CI evidence. Release HOLD.

Target: existing draft branch `astra/driverlab-wave-15`. Candidate documentation commit is recorded by Git history and PR head (not self-referenced). Next owner: project maintainer / authorized engineering agent.

## Next bounded task / Nächster Arbeitsschritt
Reproduce CMake/Rust/JS and kernel CI; confirm matching WDK toolset; build exact source and record artifacts. Signed disposable VM only after authorization.

Allowed next scope: tests, portable SDK, CI diagnosis and WDK build preflight; platform operations require explicit authorization. Preserve all 65 prior scoped acceptances, review exact HEAD before changes, avoid duplicate PRs and retain failing tests. Acceptance: command, exit code, source SHA, artifact or job reference; distinguish NOT_RUN from failure. Rollback: revert the relevant feature commit on its branch; do not rewrite shared history.

DE: Keine ungeprüften Merges oder Kosten; Blocker in Evidence dokumentieren. EN: No unreviewed merges or spending; document blockers in Evidence.

[Plan](PLAN.md) · [Evidence](EVIDENCE.md) · [Agent contract](../AGENTS.md)

## Documentation V2 handoff
Run `python tools/docs_sdk.py validate` and the focused SDK tests before review; resolve missing links, malformed SVG or drift without editing the ledger to manufacture a pass. Existing product regression remains required. [SDK](DOCS-SDK.md).

## V3 maintenance
Run `python tools/docs_v3.py check` and focused V2/V3 tests; review generated changes, signed evidence and unresolved platform gates. Never store private keys or treat a signed packet as release approval. [V3 guide](DOCS-V3.md).
