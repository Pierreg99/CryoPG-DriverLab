import copy
import hashlib
import io
import json
import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
from tools.docs_sdk import render
from tools.docs_v3 import plugins, roadmap, dashboard, dag, outputs, package, check, sign, review, PACKAGE, GATES

MANIFEST = {'version': 1, 'plugins': [
    {'id':'roadmap','capability':'roadmap','requires':[]},
    {'id':'dashboard','capability':'dashboard','requires':['roadmap']},
    {'id':'dag','capability':'dag','requires':['dashboard']},
    {'id':'package','capability':'package','requires':['dag']}]}
ROWS = [{'id': i, 'status': 'open', 'task': f'Phase {i}'} for i in range(1, 101)]


def has_openssl3():
    if not shutil.which('openssl'):
        return False
    try:
        r = subprocess.run(['openssl', 'version'], capture_output=True, timeout=5, check=True)
        return r.stdout.startswith(b'OpenSSL 3.')
    except (OSError, subprocess.SubprocessError):
        return False


class V3Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup); self.root = Path(tmp.name)

    def test_plugins(self):
        self.assertEqual([p['id'] for p in plugins(MANIFEST)], ['roadmap','dashboard','dag','package'])
        data = copy.deepcopy(MANIFEST); data['plugins'].reverse()
        self.assertEqual(plugins(data), plugins(MANIFEST))

    def test_invalid_plugins(self):
        for deps in (['package'], ['missing'], ['roadmap','roadmap']):
            data = copy.deepcopy(MANIFEST); data['plugins'][0]['requires'] = deps
            with self.assertRaises(ValueError): plugins(data)
        data = copy.deepcopy(MANIFEST); data['plugins'][0]['exec'] = 'shell'
        with self.assertRaises(ValueError): plugins(data)

    def test_render(self):
        self.assertIn('| 100 | Phase 100 | open |', roadmap(ROWS))
        self.assertIn('Open 100', dashboard(ROWS))
        self.assertEqual(dag(MANIFEST), dag(MANIFEST))
        rows = copy.deepcopy(ROWS); rows[0]['task'] = '<script>'
        with self.assertRaises(ValueError): roadmap(rows)

    def fixture(self):
        r = self.root; (r/'docs/generated').mkdir(parents=True); (r/'assets/cta').mkdir(parents=True)
        (r/'docs/DOCS-V3.md').write_text('# SDK')
        (r/'docs/phases.json').write_text(json.dumps(ROWS)); (r/'docs/plugins.json').write_text(json.dumps(MANIFEST))
        (r/'docs/PROGRESS.generated.md').write_bytes(render(ROWS).encode())
        (r/'README.md').write_text('[Progress](docs/PROGRESS.generated.md)'); (r/'CHANGELOG.md').write_text('# Changes')
        (r/'assets/cta/a.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg"><title>A</title><desc>B</desc></svg>')
        for name,value in outputs(r).items(): (r/'docs/generated'/name).write_bytes(value.encode())

    def test_integration(self):
        self.fixture(); self.assertEqual(check(self.root)['generated'], 3)
        (self.root/'docs/generated/progress.svg').write_text('stale')
        with self.assertRaises(ValueError): check(self.root)

    def test_package(self):
        for name in PACKAGE:
            p = self.root/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(name.encode())
        (self.root/'secret.txt').write_text('not included')
        a = package(self.root); b = package(self.root)
        self.assertEqual(a,b)
        with zipfile.ZipFile(io.BytesIO(a)) as z:
            self.assertEqual(z.namelist(), sorted(PACKAGE)); self.assertIsNone(z.testzip())

    @unittest.skipUnless(has_openssl3(), 'OpenSSL 3 unavailable')
    def test_signed_review(self):
        r = self.root; private = r/'private.pem'; public = r/'public.pem'; artifact = r/'evidence.txt'; artifact.write_bytes(b'local test evidence')
        subprocess.run(['openssl','genpkey','-algorithm','ED25519','-out',str(private)],check=True,capture_output=True,timeout=15)
        subprocess.run(['openssl','pkey','-in',str(private),'-pubout','-out',str(public)],check=True,capture_output=True,timeout=15)
        pin = hashlib.sha256(public.read_bytes()).hexdigest(); repo = 'a/b'; sha = 'a'*40
        packet = {'version':1,'repository':repo,'sha':sha,'artifact_sha256':hashlib.sha256(artifact.read_bytes()).hexdigest(),'gates':{k:'pass' for k in GATES}}
        packet['gates']['platform'] = 'not_run'; env = sign(packet,repo,sha,artifact,private)
        self.assertEqual(review(env,repo,sha,artifact,public,pin)['decision'],'hold')
        tampered = copy.deepcopy(env); tampered['packet']['gates']['platform']='pass'
        for candidate, keypin, expected in ((tampered,pin,sha),(env,'0'*64,sha),(env,pin,'b'*40)):
            with self.assertRaises(ValueError): review(candidate,repo,expected,artifact,public,keypin)
        packet['gates']['platform']='pass'; env = sign(packet,repo,sha,artifact,private)
        result = review(env,repo,sha,artifact,public,pin)
        self.assertEqual(result['decision'],'eligible_for_human_review'); self.assertFalse(result['release_approved'])
        artifact.write_bytes(b'tampered')
        with self.assertRaises(ValueError): review(env,repo,sha,artifact,public,pin)
