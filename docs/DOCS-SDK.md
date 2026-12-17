# Documentation SDK v1 / Cockpit V2

Python 3.11+ standard library only. Run at repository root; `--root` may point to a trusted checkout. No network, credentials, API calls or release actions.

```sh
python tools/docs_sdk.py progress
python tools/docs_sdk.py validate
python -m unittest discover -s tests -p test_docs_sdk.py -v
python tools/docs_sdk.py ci docs/evidence/ci-v1.json Pierreg99/CryoPG-DriverLab 36b95363280143cb08f24828742f61c702b53b4e
```

Regenerate with `python tools/docs_sdk.py progress > docs/PROGRESS.generated.md` in a UTF-8 shell (Windows PowerShell 5 redirection uses UTF-16; use Python or a UTF-8 shell instead). Review the generated diff. The historical [Progress](PROGRESS.md) remains a revision-specific record; the [generated view](PROGRESS.generated.md) is the current ledger summary. Validator rejects stale generated view, missing evidence files, unsafe CTA XML and missing/escaping local file links. Link scope: simple inline Markdown links and double-quoted HTML href/src in the cockpit docs and masterclass readmes; no full Markdown parser, anchor, remote URL, screen-reader or browser-render validation. Only CTA SVGs, not all project SVGs, are parsed. SVG subset deliberately rejects processing instructions, declarations, styles, active elements and remote attributes. Not a general SVG sanitizer. Trusted checkout and regular files assumed.

## CI evidence import
Input is a local GitHub Actions run JSON or minimal fields: repository.full_name, head_sha, id, status, conclusion. Expected repository and exact SHA are separate arguments. The adapter checks identity and state, returns reported_success / reported_non_success / pending, always authenticated=false and release_approved=false. No authenticity, job coverage or release proof follows from an imported JSON. [Example input](evidence/ci-v1.json) contains only the observed V1 metadata, not a fresh run or a credential. Verify live status separately.

## API
[tools/docs_sdk.py](../tools/docs_sdk.py): load, progress, render, ci_receipt, svg_check, check_links, validate. [Regression tests](../tests/test_docs_sdk.py). Copy the two files into another compatible 100-phase repository and provide the same ledger/CTA/document structure. Version 1 intentionally targets this schema, not arbitrary project layouts.

DE: Ledger und Freigabe bleiben getrennt. Generierte Kennzahlen sind keine Produktionsfreigabe. EN: Ledger and approval stay separate. Generated counts are not production approval.
