import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


FILES = ('Android.bp','service.cpp','client_smoke.cpp','read_model.h',
         'aidl/dev/cryopg/driverlab/IVirtualDevice.aidl')
BINARIES = ('cryopg-virtual-device-lab','cryopg-virtual-device-smoke')


class ArtifactGateTests(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        root=Path(d.name)
        self.source=root/'source'
        self.aosp=root/'aosp'
        self.module=self.aosp/'external/cryolab'
        self.out=self.aosp/'out/system/bin'
        self.source.mkdir()
        self.out.mkdir(parents=True)
        (self.aosp/'build').mkdir()
        self.script=self.source/'aosp_build_gate.sh'
        shutil.copyfile(Path(__file__).with_name(self.script.name),self.script)
        for path in FILES:
            for base in (self.source,self.module):
                file=base/path
                file.parent.mkdir(parents=True,exist_ok=True)
                file.write_text(path+'\n')
        self.env=self.aosp/'build/envsetup.sh'
        self.outside=root/'outside'
        shutil.copyfile('/bin/true',self.outside)

    def run_build(self,command):
        self.env.write_text('lunch() { export ANDROID_PRODUCT_OUT="$PWD/out"; }\n'
                            'get_build_var() { echo x86_64; }\n'
                            'm() { '+command+'; }\n')
        return subprocess.run(['bash',str(self.script),'--build',str(self.aosp),
                               'aosp_x86_64-userdebug','external/cryolab'],
                              capture_output=True,text=True,timeout=10)

    def test_stale_outputs_rejected(self):
        for name in BINARIES:
            path=self.out/name
            shutil.copyfile('/bin/true',path)
            os.utime(path,(1,1))
        result=self.run_build('true')
        self.assertNotEqual(result.returncode,0,result.stdout)
        self.assertNotIn('CRYO_AOSP_BUILD_PASS',result.stdout)

    def test_fresh_synthetic_outputs(self):
        result=self.run_build('cp /bin/true "$ANDROID_PRODUCT_OUT/system/bin/cryopg-virtual-device-lab"; cp /bin/true "$ANDROID_PRODUCT_OUT/system/bin/cryopg-virtual-device-smoke"')
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn('CRYO_AOSP_BUILD_PASS',result.stdout)

    def test_escaped_output_rejected(self):
        result=self.run_build('ln -s '+str(self.outside)+' "$ANDROID_PRODUCT_OUT/system/bin/cryopg-virtual-device-lab"; cp /bin/true "$ANDROID_PRODUCT_OUT/system/bin/cryopg-virtual-device-smoke"')
        self.assertNotEqual(result.returncode,0,result.stdout)
        self.assertNotIn('CRYO_AOSP_BUILD_PASS',result.stdout)
