import struct
import tempfile
import unittest
from pathlib import Path
from pe_gate import inspect_driver


class PeGateTests(unittest.TestCase):
    def fixture(self):
        raw = bytearray(1024)
        raw[:2] = b'MZ'
        struct.pack_into('<I', raw, 60, 128)
        raw[128:132] = b'PE\0\0'
        struct.pack_into('<HHIIIHH', raw, 132, 0x8664, 1, 0, 0, 0, 240, 2)
        struct.pack_into('<H', raw, 152, 0x20b)
        struct.pack_into('<I', raw, 168, 4096)
        struct.pack_into('<II', raw, 208, 8192, 512)
        struct.pack_into('<H', raw, 220, 1)
        struct.pack_into('<IIII', raw, 400, 512, 4096, 512, 512)
        struct.pack_into('<I', raw, 428, 0x60000020)
        return raw

    def check(self, raw):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'fixture.sys'
            path.write_bytes(raw)
            return inspect_driver(path)

    def test_native_image(self):
        result = self.check(self.fixture())
        self.assertEqual(result['structural_check'], 'pass')
        self.assertEqual(result['kernel_execution'], 'NOT_RUN')

    def test_truncated(self):
        for size in (2, 130, 430, 600):
            with self.assertRaises(ValueError): self.check(self.fixture()[:size])

    def test_wrong_machine_or_subsystem(self):
        for offset, value in ((132, 0x14c), (220, 3)):
            raw = self.fixture()
            struct.pack_into('<H', raw, offset, value)
            with self.assertRaises(ValueError): self.check(raw)

    def test_invalid_entry_and_section(self):
        for offset, value in ((168, 8192), (412, 1024), (428, 0)):
            raw = self.fixture()
            struct.pack_into('<I', raw, offset, value)
            with self.assertRaises(ValueError): self.check(raw)
