"""Bounded PE32+ structural check for an x64 native driver build receipt."""
import argparse
import hashlib
import json
import struct
from pathlib import Path

MAX_BYTES = 32 * 1024 * 1024


def inspect_driver(path):
    with Path(path).open('rb') as f:
        data = f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES or len(data) < 64 or data[:2] != b'MZ':
        raise ValueError('invalid DOS header or size')
    pe = struct.unpack_from('<I', data, 60)[0]
    if pe < 64 or pe + 24 > len(data) or data[pe:pe+4] != b'PE\0\0':
        raise ValueError('invalid PE header')
    machine, count, _, _, _, opt_size, flags = struct.unpack_from('<HHIIIHH', data, pe+4)
    opt = pe + 24
    table = opt + opt_size
    if machine != 0x8664 or not 1 <= count <= 96 or not flags & 2:
        raise ValueError('expected executable x64 image')
    if opt_size < 112 or table + count*40 > len(data):
        raise ValueError('truncated optional header or section table')
    if struct.unpack_from('<H', data, opt)[0] != 0x20b or struct.unpack_from('<H', data, opt+68)[0] != 1:
        raise ValueError('expected PE32+ native subsystem')
    entry = struct.unpack_from('<I', data, opt+16)[0]
    image_size, header_size = struct.unpack_from('<II', data, opt+56)
    if not table + count*40 <= header_size <= len(data) or not 0 < entry < image_size:
        raise ValueError('invalid image headers or entry point')
    executable_entry = False
    for i in range(count):
        off = table + i*40
        virtual_size, address, raw_size, raw_offset = struct.unpack_from('<IIII', data, off+8)
        characteristics = struct.unpack_from('<I', data, off+36)[0]
        if raw_size and (raw_offset < header_size or raw_offset + raw_size > len(data)):
            raise ValueError('section data outside file')
        if address + max(virtual_size, raw_size) > image_size:
            raise ValueError('section outside virtual image')
        if characteristics & 0x20000000 and address <= entry < address + min(virtual_size, raw_size):
            executable_entry = True
    if not executable_entry:
        raise ValueError('entry point not in file-backed executable section')
    return {'machine': 'x64', 'format': 'PE32+', 'subsystem': 'native', 'sections': count,
            'sha256': hashlib.sha256(data).hexdigest(), 'structural_check': 'pass',
            'signature': 'NOT_VERIFIED', 'kernel_execution': 'NOT_RUN'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file')
    args = p.parse_args()
    try:
        print(json.dumps(inspect_driver(args.file)))
    except (OSError, ValueError) as exc:
        p.exit(2, str(exc)+'\n')


if __name__ == '__main__':
    main()
