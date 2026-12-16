import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


FILES = ("Android.bp", "service.cpp", "client_smoke.cpp", "read_model.h",
         "aidl/dev/cryopg/driverlab/IVirtualDevice.aidl")


class AospPreflightTests(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        self.source = self.root / "source"
        self.aosp = self.root / "aosp"
        self.module = self.aosp / "external" / "cryolab"
        self.source.mkdir()
        (self.aosp / "build").mkdir(parents=True)
        (self.aosp / "build/envsetup.sh").write_text("exit 99\n")
        self.script = self.source / "aosp_build_gate.sh"
        shutil.copyfile(Path(__file__).with_name(self.script.name), self.script)
        for path in FILES:
            for base in (self.source, self.module):
                file = base / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(path + "\n")

    def run_check(self, target="aosp_x86_64-userdebug", module="external/cryolab"):
        return subprocess.run(["bash", str(self.script), "--check-only", str(self.aosp), target, module],
                              capture_output=True, text=True, timeout=10)

    def test_preflight_only(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("CRYO_AOSP_PREFLIGHT_PASS", result.stdout)
        self.assertNotIn("CRYO_AOSP_BUILD_PASS", result.stdout)

    def test_mismatch(self):
        (self.module / "service.cpp").write_text("changed")
        self.assertNotEqual(self.run_check().returncode, 0)

    def test_invalid_target(self):
        self.assertNotEqual(self.run_check(target="bad;exit 0").returncode, 0)

    def test_escape(self):
        link = self.module / "service.cpp"
        link.unlink()
        link.symlink_to(self.source / "service.cpp")
        self.assertNotEqual(self.run_check().returncode, 0)
        self.assertNotEqual(self.run_check(module="../source").returncode, 0)
