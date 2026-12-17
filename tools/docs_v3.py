"""Offline documentation extensions; declarative plugins and signed review packets."""
import argparse
import base64
import hashlib
import io
import json
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
if __package__:
    from .docs_sdk import load, progress, validate, svg_check, check_links
else:
    from docs_sdk import load, progress, validate, svg_check, check_links

CAPS = {'roadmap', 'dashboard', 'dag', 'package'}
GATES = {'ci', 'regression', 'security', 'platform', 'documentation'}
PACKAGE = ('tools/docs_sdk.py', 'tools/docs_v3.py', 'tests/test_docs_sdk.py', 'tests/test_docs_v3.py', 'docs/plugins.json')
HEX = re.compile(r'[0-9a-f]{64}\Z')


def plugins(data):
    if not isinstance(data, dict) or set(data) != {'version', 'plugins'} or type(data['version']) is not int or data['version'] != 1:
        raise ValueError('invalid plugin manifest')
    rows = data['plugins']
    if not isinstance(rows, list) or not 1 <= len(rows) <= 16:
        raise ValueError('plugin limit')
    items = {}
    for p in rows:
        if not isinstance(p, dict) or set(p) != {'id', 'capability', 'requires'}:
            raise ValueError('invalid plugin fields')
        name, cap, deps = p['id'], p['capability'], p['requires']
        if not isinstance(name, str) or not re.fullmatch(r'[a-z][a-z0-9-]{0,23}', name) or name in items or not isinstance(cap, str) or cap not in CAPS:
            raise ValueError('invalid plugin identity or capability')
        if not isinstance(deps, list) or not all(isinstance(d, str) for d in deps) or len(deps) != len(set(deps)):
            raise ValueError('invalid dependencies')
        items[name] = p
    if {p['capability'] for p in rows} != CAPS or len(rows) != len(CAPS):
        raise ValueError('exactly one plugin per built-in capability required')
    if any(d not in items for p in rows for d in p['requires']):
        raise ValueError('unknown dependency')
    order = []
    while len(order) < len(items):
        ready = sorted(k for k, p in items.items() if k not in order and all(d in order for d in p['requires']))
        if not ready:
            raise ValueError('dependency cycle')
        order.extend(ready)
    return [items[k] for k in order]


def roadmap(rows):
    progress(rows)
    lines = ['# Generated roadmap / Generierte Roadmap', '', '| Phase | Task | State |', '|---:|---|---|']
    for row in rows:
        name = row.get('task')
        if not isinstance(name, str) or not 1 <= len(name) <= 160 or any(c in name for c in '\r\n<>[]' + chr(96)):
            raise ValueError('invalid task label')
        lines.append(f"| {row['id']} | {name.replace('|', '&#124;')} | {row['status']} |")
    return '\n'.join(lines) + '\n\nDerived from phases.json; not release approval.\n'


def dashboard(rows):
    c = progress(rows)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="144" viewBox="0 0 600 144">', '<title>Phase progress</title><desc>Historical scoped acceptance, awaiting review, and open gates.</desc>', '<rect width="600" height="144" rx="12" fill="#080D26"/>', '<text x="20" y="29" font-size="19" fill="#E8EBFF">ASTRA / Phase ledger</text>']
    x = 20
    for k, color in zip(('verified', 'awaiting', 'open'), ('#58F4EC', '#9898FF', '#EE84D6')):
        width = c[k] * 5
        if width:
            out.append(f'<rect x="{x}" y="48" width="{width}" height="18" fill="{color}"/>')
        x += width
    out.append(f'<text x="20" y="98" font-size="15" fill="#E8EBFF">Verified {c["verified"]} / Awaiting {c["awaiting"]} / Open {c["open"]}</text>')
    out.append('<text x="20" y="122" font-size="12" fill="#C4CFEF">Scoped ledger counts, not production readiness.</text></svg>')
    return '\n'.join(out) + '\n'


def dag(data):
    rows = plugins(data)
    idx = {p['id']: i for i, p in enumerate(rows)}
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="304" viewBox="0 0 600 304">', '<title>Plugin dependency graph</title><desc>Arrows point from prerequisite to dependent plugin.</desc>', '<rect width="600" height="304" rx="12" fill="#080D26"/>']
    for i, p in enumerate(rows):
        y = 24 + i * 68
        for j, dep in enumerate(sorted(p['requires'])):
            sy = 24 + idx[dep] * 68 + 21
            lane = 290 + 22 * (i * 3 + j)
            out.append(f'<path d="M260 {sy} H{lane} V{y+21} H266 M266 {y+21} l8 -5 M266 {y+21} l8 5" fill="none" stroke="#9898FF" stroke-width="2"/>')
        out.append(f'<rect x="20" y="{y}" width="240" height="42" rx="8" fill="#1B1F49" stroke="#58F4EC"/>')
        out.append(f'<text x="32" y="{y+26}" font-size="15" fill="#E8EBFF">{p["id"]}: {p["capability"]}</text>')
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def outputs(root):
    rows = load(root / 'docs/phases.json')
    manifest = load(root / 'docs/plugins.json')
    handlers = {'roadmap': ('ROADMAP.generated.md', lambda: roadmap(rows)), 'dashboard': ('progress.svg', lambda: dashboard(rows)), 'dag': ('plugins.svg', lambda: dag(manifest))}
    result = {}
    for plugin in plugins(manifest):
        if plugin['capability'] in handlers:
            name, handler = handlers[plugin['capability']]
            result[name] = handler()
    return result


def read_bounded(path, limit=8_388_608):
    p = Path(path)
    if not p.is_file():
        raise ValueError('regular file required')
    with p.open('rb') as f:
        data = f.read(limit + 1)
    if len(data) > limit:
        raise ValueError('file exceeds limit')
    return data


def packet_bytes(packet, repo, sha, artifact):
    if not isinstance(packet, dict) or set(packet) != {'version', 'repository', 'sha', 'artifact_sha256', 'gates'} or type(packet['version']) is not int or packet['version'] != 1:
        raise ValueError('invalid evidence packet')
    if not isinstance(repo, str) or not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo) or not isinstance(sha, str) or not re.fullmatch(r'[0-9a-f]{40}', sha) or packet['repository'] != repo or packet['sha'] != sha:
        raise ValueError('revision mismatch')
    if packet['artifact_sha256'] != hashlib.sha256(read_bounded(artifact)).hexdigest():
        raise ValueError('artifact digest mismatch')
    g = packet['gates']
    if not isinstance(g, dict) or set(g) != GATES or any(v not in ('pass', 'fail', 'not_run') for v in g.values()):
        raise ValueError('invalid gate states')
    return json.dumps(packet, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('ascii')


def openssl(args):
    result = subprocess.run(['openssl', *args], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15, check=False)
    if result.returncode:
        raise ValueError('OpenSSL operation failed')


def sign(packet, repo, sha, artifact, private_key):
    data = packet_bytes(packet, repo, sha, artifact)
    with tempfile.TemporaryDirectory() as d:
        msg, sig = Path(d)/'msg', Path(d)/'sig'
        msg.write_bytes(data)
        openssl(['pkeyutl', '-sign', '-rawin', '-inkey', str(Path(private_key).resolve()), '-in', str(msg), '-out', str(sig)])
        raw = read_bounded(sig, 64)
        if len(raw) != 64:
            raise ValueError('expected Ed25519 signature')
    return {'packet': packet, 'signature': base64.b64encode(raw).decode('ascii')}


def review(envelope, repo, sha, artifact, public_key, pinned_sha256):
    if not isinstance(envelope, dict) or set(envelope) != {'packet', 'signature'} or not isinstance(pinned_sha256, str) or not HEX.fullmatch(pinned_sha256):
        raise ValueError('invalid review envelope or key pin')
    key = read_bounded(public_key, 16384)
    if hashlib.sha256(key).hexdigest() != pinned_sha256:
        raise ValueError('public key pin mismatch')
    data = packet_bytes(envelope['packet'], repo, sha, artifact)
    sig = envelope['signature']
    if not isinstance(sig, str) or len(sig) != 88:
        raise ValueError('invalid signature encoding')
    raw = base64.b64decode(sig, validate=True)
    if len(raw) != 64:
        raise ValueError('expected Ed25519 signature')
    with tempfile.TemporaryDirectory() as d:
        msg, signature, pub = (Path(d)/n for n in ('msg', 'sig', 'pub'))
        msg.write_bytes(data); signature.write_bytes(raw); pub.write_bytes(key)
        # Ed25519 SubjectPublicKeyInfo has this exact 12-byte DER prefix and 32-byte key.
        der = Path(d)/'pub.der'
        openssl(['pkey', '-pubin', '-in', str(pub), '-outform', 'DER', '-out', str(der)])
        encoded = read_bounded(der, 44)
        if len(encoded) != 44 or not encoded.startswith(bytes.fromhex('302a300506032b6570032100')):
            raise ValueError('expected Ed25519 public key')
        openssl(['pkeyutl', '-verify', '-rawin', '-pubin', '-inkey', str(pub), '-in', str(msg), '-sigfile', str(signature)])
    pending = sorted(k for k, v in envelope['packet']['gates'].items() if v != 'pass')
    return {'repository': repo, 'sha': sha, 'public_key_sha256': pinned_sha256, 'artifact_sha256': envelope['packet']['artifact_sha256'], 'signature_verified': True, 'artifact_digest_verified': True, 'pending_gates': pending, 'decision': 'hold' if pending else 'eligible_for_human_review', 'release_approved': False}


def package(root):
    root = Path(root).resolve()
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, 'w', compression=zipfile.ZIP_STORED) as z:
        for name in sorted(PACKAGE):
            info = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            info.create_system = 3; info.external_attr = 0o100644 << 16
            path = root / name
            if path.resolve() != path:
                raise ValueError('package symlinks denied')
            z.writestr(info, read_bounded(path, 200_000))
    return stream.getvalue()


def check(root):
    result = validate(root)
    result['links'] += check_links(root, root / 'docs/DOCS-V3.md')
    for name, value in outputs(root).items():
        path = root / 'docs/generated' / name
        if path.read_text(encoding='utf-8') != value:
            raise ValueError('stale generated output: ' + name)
        if name.endswith('.svg'):
            svg_check(path)
    return {**result, 'plugins': 4, 'generated': 3, 'release_approved': False}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', default='.')
    sub = p.add_subparsers(dest='command', required=True)
    sub.add_parser('check')
    for cmd in ('generate', 'package'):
        sub.add_parser(cmd).add_argument('output')
    for cmd in ('sign', 'review'):
        q = sub.add_parser(cmd)
        for arg in ('input', 'repo', 'sha', 'artifact', 'key'):
            q.add_argument(arg)
        if cmd == 'review': q.add_argument('pin')
    a = p.parse_args(argv); root = Path(a.root).resolve()
    try:
        if a.command == 'check': result = check(root)
        elif a.command == 'generate':
            values = outputs(root); dest = Path(a.output); dest.mkdir()
            for name, value in values.items(): (dest/name).write_bytes(value.encode('utf-8'))
            result = {'generated': sorted(values)}
        elif a.command == 'package':
            data = package(root)
            with Path(a.output).open('xb') as f: f.write(data)
            result = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
        elif a.command == 'sign': result = sign(load(a.input), a.repo, a.sha, a.artifact, a.key)
        else: result = review(load(a.input), a.repo, a.sha, a.artifact, a.key, a.pin)
        print(json.dumps(result, sort_keys=True)); return 0
    except (ValueError, OSError, TypeError, RecursionError, ET.ParseError, subprocess.SubprocessError) as e:
        p.exit(2, 'Docs V3: ' + str(e) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
