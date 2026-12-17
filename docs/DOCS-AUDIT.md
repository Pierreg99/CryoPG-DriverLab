# Documentation audit / Dokumentationsprüfung

Baseline: `aae22e28b996462a66cae9cbf67f7c9deaa397c9`. Static generated candidate review before Git commit; subsequent CI remains separate.

- 89 relative file link occurrences in candidate Markdown/HTML attributes checked against complete baseline tree plus candidate paths; zero missing. External URLs not exhaustively tested; CI/PR verified through GitHub metadata. No new fragment anchors.
- 7 local SVGs generated from fixed templates with title/desc, nonempty image alt labels and plain link fallback. String checks reject scripts, event handlers, remote href/src, foreignObject and DOCTYPE. Full independent XML parser and actual GitHub rendering NOT_RUN.
- Calculated text/background contrast (sRGB relative luminance): primary 16.20:1, secondary 12.34:1, cyan 14.20:1 against #080D26. This is not a complete accessibility audit.
- Existing README quickstart, historical sections, existing phase scopes and scripts retained. No license file present at baseline tree; no license or redistribution claim invented.
- Mobile/desktop, light/dark, keyboard and screen-reader rendering NOT_RUN. New CI pending at authoring. No production acceptance or external actions.

[Evidence](EVIDENCE.md) · [README](../README.md)

## V2 evidence
Local Python 3.13 focused suite: `python -W error::ResourceWarning -m unittest discover -s tests -v` in an isolated two-file SDK/test directory, eight tests passed, including XML parsing, unsafe constructs, escaping links, duplicate JSON, identity mismatch and stale output. Tested blobs tools/docs_sdk.py 62aad3382d45782a0fbae04ff224f9df8cf36d75 and tests/test_docs_sdk.py 0788749e176e2e7d14d0e07a53b4a61bcb4b08cd; compare after commit. This does not constitute a full repository run. Full checkout validator and existing product regressions NOT_RUN locally. New CI pending at authoring. No browser/accessibility claim. [SDK scope](DOCS-SDK.md).
