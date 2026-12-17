# Documentation Cockpit V3 / SDK extension

Python 3.11+ and standard library; Ed25519 signing/review requires trusted local OpenSSL 3.x on PATH. No network, automatic release or secret generation except ephemeral tests.

## Commands

```sh
python tools/docs_v3.py check
python tools/docs_v3.py generate new-generated-dir
python tools/docs_v3.py package sdk.zip
python -m unittest discover -s tests -p 'test_docs*.py' -v
```

Generate into a new directory, review the three outputs and copy them into `docs/generated/` deliberately. `check` combines V2 validation with drift checks, XML parsing and this guide's link checks. [Generated roadmap](generated/ROADMAP.generated.md) · [Dashboard](generated/progress.svg) · [Plugin DAG](generated/plugins.svg). The [plugin manifest](plugins.json) declares four built-in capabilities; dependency ordering applies to generation. Packaging is an explicit separate command, not automatic. Unknown fields/capabilities and cycles are denied. No arbitrary Python imports, shell plugins or external providers.

## Signed evidence
Create a local JSON packet with exactly `version:1`, `repository`, `sha` (40 lowercase hex), `artifact_sha256` (SHA-256 of a reviewed local file, <=8 MiB), and `gates` containing ci, regression, security, platform and documentation, each pass/fail/not_run. Review real evidence before marking any pass. Provide your own authorized Ed25519 PEM keys, kept outside the repository. Never commit private keys. Run:

```sh
python tools/docs_v3.py sign packet.json OWNER/REPO COMMIT_SHA evidence.zip private.pem > envelope.json
python tools/docs_v3.py review envelope.json OWNER/REPO COMMIT_SHA evidence.zip public.pem PUBLIC_KEY_FILE_SHA256
```

Key pin must be independently trusted (SHA-256 of exact public PEM file). The packet is canonical JSON, signed using Ed25519, and review verifies key type, pin, artifact digest and exact repository/SHA. A valid signature authenticates the packet to that key, not the underlying gate claims, reviewer identity, CI provider or evidence completeness. No key enrollment/revocation, expiry, timestamp authority or multi-reviewer policy. Any non-pass gate returns hold; all pass means eligible_for_human_review only. release_approved is always false. Actual release remains HOLD until authorized human approval and real platform evidence. Trusted local regular files and OpenSSL executable assumed; no production keys used here. On unsupported OpenSSL versions the cryptography test is explicitly skipped, not considered passed.

## Reproducible package
Five allowlisted SDK/test/manifest files, sorted ZIP_STORED entries, fixed 1980 timestamps and file permissions. No ledger, credentials or other project files. Same exact input bytes yield same package; different checkout line endings may differ. New output file only. Not a published wheel or signed release. [V2 SDK](DOCS-SDK.md) · [Regression tests](../tests/test_docs_v3.py).

DE: Signatur und Prüfsumme sind keine Freigabe. Plattformnachweise und menschliche Abnahme bleiben erforderlich. EN: Signatures and digests do not authorize releases.
