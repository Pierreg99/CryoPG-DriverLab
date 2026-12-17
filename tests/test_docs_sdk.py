import json
import tempfile
import unittest
from pathlib import Path
from tools.docs_sdk import progress, render, ci_receipt, svg_check, check_links, load, validate

SHA = 'a' * 40


class DocsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_progress(self):
        rows = [{'id': i, 'status': 'open'} for i in range(1, 101)]
        rows[0].update(status='verified', verified_commit=SHA, evidence=['proof.md'])
        rows[1]['status'] = 'implemented-unverified'
        self.assertEqual(progress(rows), {'verified': 1, 'awaiting': 1, 'open': 98})
        self.assertEqual(render(rows), render(rows))
        rows[0].pop('evidence')
        with self.assertRaises(ValueError): progress(rows)

    def test_bad_ids(self):
        rows = [{'id': i, 'status': 'open'} for i in range(1, 101)]
        rows[0]['id'] = True
        with self.assertRaises(ValueError): progress(rows)

    def test_ci(self):
        raw = {'repository': {'full_name': 'a/b'}, 'head_sha': SHA, 'id': 42, 'status': 'completed', 'conclusion': 'success'}
        result = ci_receipt(raw, 'a/b', SHA)
        self.assertEqual(result['state'], 'reported_success')
        self.assertFalse(result['authenticated'])
        self.assertFalse(result['release_approved'])
        with self.assertRaises(ValueError): ci_receipt(raw, 'a/b', 'b'*40)
        raw['conclusion'] = 'failure'
        self.assertEqual(ci_receipt(raw, 'a/b', SHA)['state'], 'reported_non_success')
        raw.update(status='queued', conclusion=None)
        self.assertEqual(ci_receipt(raw, 'a/b', SHA)['state'], 'pending')

    def test_duplicate_json(self):
        p = self.root / 'input.json'; p.write_text('{"a":1,"a":2}')
        with self.assertRaises(ValueError): load(p)

    def test_svg(self):
        p = self.root / 'a.svg'
        base = '<svg xmlns="http://www.w3.org/2000/svg"><title>A</title><desc>B</desc>{}</svg>'
        p.write_text(base.format('<rect width="1" height="1"/>'))
        svg_check(p)
        for tag in ('<script/>', '<rect onclick="x"/>', '<rect fill="url(https://x)"/>', '<image href="x"/>'):
            p.write_text(base.format(tag))
            with self.assertRaises(ValueError): svg_check(p)

    def test_links(self):
        p = self.root / 'README.md'; q = self.root / 'other.md'; q.touch()
        p.write_text('[ok](other.md)')
        self.assertEqual(check_links(self.root, p), 1)
        for target in ('missing.md', '../escape.md', '%2e%2e/escape.md'):
            p.write_text('[bad](' + target + ')')
            with self.assertRaises(ValueError): check_links(self.root, p)

    def test_validate_fixture_and_staleness(self):
        rows = [{'id': i, 'status': 'open'} for i in range(1, 101)]
        docs = self.root / 'docs'; docs.mkdir()
        cta = self.root / 'assets/cta'; cta.mkdir(parents=True)
        (docs / 'phases.json').write_text(json.dumps(rows))
        (docs / 'PROGRESS.generated.md').write_text(render(rows), encoding='utf-8')
        (self.root / 'README.md').write_text('[Progress](docs/PROGRESS.generated.md)')
        (self.root / 'CHANGELOG.md').write_text('# Changes')
        (cta / 'a.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"><title>A</title><desc>B</desc></svg>')
        self.assertEqual(validate(self.root)['svgs'], 1)
        (docs / 'PROGRESS.generated.md').write_text('stale')
        with self.assertRaises(ValueError): validate(self.root)

    def test_svg_processing_instruction(self):
        p = self.root / 'a.svg'
        p.write_text('<?xml-stylesheet href="https://example.invalid/a.css"?><svg xmlns="http://www.w3.org/2000/svg"><title>A</title><desc>B</desc></svg>')
        with self.assertRaises(ValueError): svg_check(p)
