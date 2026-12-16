import subprocess
import unittest
from emulator_gate import run_gate


class EmulatorGateTests(unittest.TestCase):
    def fake(self, overrides=None):
        values={
            ("get-state",):"device",
            ("shell","getprop","ro.kernel.qemu"):"1",
            ("shell","getprop","sys.boot_completed"):"1",
            ("shell","getprop","ro.build.fingerprint"):"lab/test:1",
            ("shell","getprop","ro.build.version.sdk"):"35",
            ("shell","getenforce"):"Enforcing",
            ("shell","/system/bin/cryopg-virtual-device-smoke"):"CRYO_BINDER_PASS",
        }
        values.update(overrides or {})
        self.calls=[]
        def runner(args, **kwargs):
            self.calls.append(args)
            self.assertEqual(args[:3],["adb","-s","emulator-5554"])
            self.assertEqual(kwargs["timeout"],30)
            value=values[tuple(args[3:])]
            return subprocess.CompletedProcess(args,0,value,"")
        return runner

    def test_pass_marker(self):
        result=run_gate("emulator-5554","lab/test:1",runner=self.fake())
        self.assertEqual(result["marker"],"CRYO_BINDER_PASS")
        self.assertEqual(len(self.calls),7)

    def test_reject_physical(self):
        runner=self.fake()
        with self.assertRaises(ValueError):run_gate("physical-device","lab/test:1",runner=runner)
        self.assertEqual(self.calls,[])

    def test_reject_fingerprint(self):
        with self.assertRaises(RuntimeError):run_gate("emulator-5554","wrong",runner=self.fake())
        self.assertEqual(len(self.calls),4)

    def test_reject_permissive(self):
        with self.assertRaises(RuntimeError):run_gate("emulator-5554","lab/test:1",runner=self.fake({("shell","getenforce"):"Permissive"}))
        self.assertEqual(len(self.calls),6)

    def test_reject_missing_marker(self):
        with self.assertRaises(RuntimeError):run_gate("emulator-5554","lab/test:1",runner=self.fake({("shell","/system/bin/cryopg-virtual-device-smoke"):"NOT_CRyo"}))


if __name__ == "__main__":unittest.main()
