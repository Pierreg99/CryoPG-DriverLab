# Handover / Betriebsübergabe

**Evidence baseline / Nachweisstand:** `aae22e28b996462a66cae9cbf67f7c9deaa397c9` · [PR #14](https://github.com/Pierreg99/CryoPG-DriverLab/pull/14) · [CI 49931640408](https://github.com/Pierreg99/CryoPG-DriverLab/actions/runs/49931640408).

SUCCESS — 9/9 jobs; 22/22 CTests and 10,000 fuzz runs in inspected logs. New documentation revision has separate CI evidence. Release HOLD.

Maintenance owner: repository maintainer. Delivery state: draft for review; no production deployment authorized. Operational entry points and requirements are preserved in the [README quickstart](../README.md).

Use portable simulation first. Do not load drivers on the host or perform real hardware writes. Native Windows/AOSP and actual hardware need isolated, explicitly authorized environments and reviewed signing/ACL/policy evidence.

Recovery: record exact HEAD and failed command, preserve existing evidence and private local data, revert only the offending feature commit after review. Do not reset shared branches or automatically rerun costly workloads. Release requires explicit human acceptance and all mandatory platform/security gates.

DE: Betrieb nur im dokumentierten Umfang; keine automatische Veröffentlichung. EN: Operate only within the documented scope; no automatic publishing.

[Security](../SECURITY.md) · [Plan](PLAN.md) · [Progress](PROGRESS.md) · [Handoff](HANDOFF.md)

## Documentation V2 operation
SDK runs offline from a trusted checkout; generated progress is derived, not authoritative. CI inputs are untrusted metadata. Revert the V2 documentation commit on its branch if necessary. [SDK](DOCS-SDK.md).

## V3 maintenance
Run `python tools/docs_v3.py check` and focused V2/V3 tests; review generated changes, signed evidence and unresolved platform gates. Never store private keys or treat a signed packet as release approval. [V3 guide](DOCS-V3.md).
