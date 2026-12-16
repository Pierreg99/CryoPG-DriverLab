import subprocess
import unittest
from emulator_gate import run_gate

CLIENT='/system/bin/cryopg-virtual-device-smoke'
SERVICE='/system/bin/cryopg-virtual-device-lab'
HASHES={'client':'a'*64,'service':'b'*64}


class EmulatorHashTests(unittest.TestCase):
    def fake(self, *, mismatch=False, changed=False):
        self.calls=[]
        counts={}
        values={('get-state',):'device',('shell','getprop','ro.kernel.qemu'):'1',
                ('shell','getprop','sys.boot_completed'):'1',('shell','getprop','ro.build.fingerprint'):'lab/test:1',
                ('shell','getprop','ro.build.version.sdk'):'35',('shell','getenforce'):'Enforcing',
                ('shell',CLIENT):'CRYO_BINDER_PASS'}
        def runner(args, **kwargs):
            self.assertEqual(args[:3],['adb','-s','emulator-5554'])
            key=tuple(args[3:]);self.calls.append(key);counts[key]=counts.get(key,0)+1
            if key[:2]==('shell','sha256sum'):
                path=key[2];role='client' if path==CLIENT else 'service'
                value=HASHES[role] if not (role=='client' and (mismatch or (changed and counts[key]>1))) else 'c'*64
                output=value+'  '+path
            else:output=values[key]
            return subprocess.CompletedProcess(args,0,output,'')
        return runner

    def test_hash_bound_pass(self):
        result=run_gate('emulator-5554','lab/test:1',runner=self.fake(),expected_hashes=HASHES)
        self.assertEqual(result['artifact_hashes'],HASHES)
        self.assertEqual(self.calls.count(('shell','sha256sum',CLIENT)),2)
        self.assertEqual(self.calls.count(('shell','sha256sum',SERVICE)),2)

    def test_invalid_hash_rejected_before_adb(self):
        runner=self.fake()
        with self.assertRaises(ValueError):run_gate('emulator-5554','lab/test:1',runner=runner,expected_hashes={'client':'a'*64})
        self.assertEqual(self.calls,[])

    def test_wrong_hash_prevents_smoke(self):
        with self.assertRaises(RuntimeError):run_gate('emulator-5554','lab/test:1',runner=self.fake(mismatch=True),expected_hashes=HASHES)
        self.assertNotIn(('shell',CLIENT),self.calls)

    def test_changed_hash_invalidates_receipt(self):
        with self.assertRaises(RuntimeError):run_gate('emulator-5554','lab/test:1',runner=self.fake(changed=True),expected_hashes=HASHES)
        self.assertIn(('shell',CLIENT),self.calls)
