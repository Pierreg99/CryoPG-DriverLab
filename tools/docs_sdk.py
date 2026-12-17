"""Portable offline documentation SDK, schema version 1."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

VERSION = 1
STATES = {'verified', 'artifact-unverified', 'implemented-unverified', 'open', 'planned', 'platform-gated'}
SHA = re.compile(r'[0-9a-f]{40}\Z')


def load(path):
    with Path(path).open('rb') as f:
        raw = f.read(2_000_001)
    if len(raw) > 2_000_000:
        raise ValueError('JSON input too large')
    def unique(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError('duplicate JSON key')
            result[k] = v
        return result
    return json.loads(raw, object_pairs_hook=unique)


def progress(rows):
    if not isinstance(rows, list) or len(rows) != 100:
        raise ValueError('expected 100 phases')
    counts = dict(verified=0, awaiting=0, open=0)
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or type(row.get('id')) is not int or row['id'] != i or row.get('status') not in STATES:
            raise ValueError('invalid phase')
        if row['status'] == 'verified':
            if not isinstance(row.get('verified_commit'), str) or not SHA.fullmatch(row['verified_commit']) or not isinstance(row.get('evidence'), list) or not row['evidence'] or not all(isinstance(p, str) and p for p in row['evidence']):
                raise ValueError('verified phase lacks evidence')
            counts['verified'] += 1
        elif row['status'].endswith('-unverified'):
            counts['awaiting'] += 1
        else:
            counts['open'] += 1
    return counts


def render(rows):
    c = progress(rows)
    return '# Generated progress / Generierter Fortschritt\n\n| Status | Count |\n|---|---:|\n' + ''.join(f'| {key} | {value} |\n' for key, value in c.items()) + '\n100 phases; scoped historical evidence, not release readiness. Generated from phases.json.\n'


def ci_receipt(raw, repo, sha):
    if not isinstance(raw, dict) or not isinstance(repo, str) or not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo) or not isinstance(sha, str) or not SHA.fullmatch(sha):
        raise ValueError('invalid expected identity')
    if not isinstance(raw.get('repository'), dict) or raw['repository'].get('full_name') != repo or raw.get('head_sha') != sha or type(raw.get('id')) is not int or raw['id'] <= 0:
        raise ValueError('run identity mismatch')
    status, conclusion = raw.get('status'), raw.get('conclusion')
    if status == 'completed' and conclusion in ('success', 'failure', 'cancelled', 'skipped', 'timed_out', 'action_required', 'neutral', 'stale', 'startup_failure'):
        state = 'reported_success' if conclusion == 'success' else 'reported_non_success'
    elif status in ('queued', 'in_progress', 'requested', 'waiting', 'pending') and conclusion is None:
        state = 'pending'
    else:
        raise ValueError('invalid run state')
    return {'version': VERSION, 'repository': repo, 'sha': sha, 'run_id': raw['id'], 'state': state, 'status': status, 'conclusion': conclusion, 'authenticated': False, 'release_approved': False}


def svg_check(path):
    with Path(path).open('rb') as f:
        raw = f.read(200_001)
    if len(raw) > 200_000 or re.search(br'<!\s*(DOCTYPE|ENTITY)', raw, re.I) or b'\x00' in raw or b'<?' in raw:
        raise ValueError('unsafe SVG encoding or declaration')
    root = ET.fromstring(raw.decode('utf-8'))
    ns = '{http://www.w3.org/2000/svg}'
    tags = {'svg', 'title', 'desc', 'rect', 'path', 'circle', 'text', 'g', 'line', 'polygon', 'polyline', 'ellipse'}
    attrs = {'width', 'height', 'viewBox', 'role', 'aria-labelledby', 'id', 'x', 'y', 'rx', 'ry', 'fill', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'd', 'cx', 'cy', 'r', 'font-family', 'font-size', 'font-weight', 'text-anchor', 'x1', 'x2', 'y1', 'y2', 'points', 'transform', 'opacity'}
    if root.tag != ns + 'svg' or not all((root.findtext(ns + name) or '').strip() for name in ('title', 'desc')):
        raise ValueError('SVG title/description required')
    for el in root.iter():
        if el.tag not in {ns + t for t in tags}:
            raise ValueError('unsupported SVG element')
        for key, val in el.attrib.items():
            if key not in attrs or re.search(r'url\s*\(|javascript:|https?:|data:', val, re.I):
                raise ValueError('unsafe SVG attribute')


LINK = re.compile(r'\]\(([^\s)]+)\)|(?:href|src)="([^"]+)"')


def check_links(root, path):
    root = Path(root).resolve()
    path = Path(path).resolve()
    path.relative_to(root)
    text = path.read_text(encoding='utf-8')
    count = 0
    for m in LINK.finditer(text):
        target = m.group(1) or m.group(2)
        u = urlsplit(target)
        if u.scheme in ('https', 'http', 'mailto'):
            continue
        if u.scheme or u.netloc or u.path.startswith('/') or '\\' in unquote(u.path):
            raise ValueError('unsupported link: ' + target)
        if not u.path:
            continue
        dest = (path.parent / unquote(u.path)).resolve()
        dest.relative_to(root)
        if not dest.is_file():
            raise ValueError('missing link: ' + target)
        count += 1
    return count


def validate(root):
    root = Path(root).resolve()
    rows = load(root / 'docs/phases.json')
    progress(rows)
    for row in rows:
        for p in row.get('evidence', []):
            dest = (root / p).resolve()
            dest.relative_to(root)
            if not dest.is_file():
                raise ValueError('missing evidence path: ' + p)
    files = [root / 'README.md', root / 'CHANGELOG.md', *sorted((root / 'docs').glob('*.md')), *sorted((root / 'masterclass').glob('*/README.md'))]
    # Scope to cockpit documents, not historical narrative links.
    names = {'README.md', 'CHANGELOG.md', 'ROADMAP.md', 'PROGRESS.md', 'PLAN.md', 'HANDOFF.md', 'HANDOVER.md', 'EVIDENCE.md', 'DOCS-AUDIT.md', 'DOCS-SDK.md', 'PROGRESS.generated.md'}
    links = sum(check_links(root, p) for p in files if p.name in names)
    svgs = sorted((root / 'assets/cta').glob('*.svg'))
    if not svgs:
        raise ValueError('missing CTA SVGs')
    for p in svgs:
        svg_check(p)
    if (root / 'docs/PROGRESS.generated.md').read_text(encoding='utf-8') != render(rows):
        raise ValueError('stale generated progress')
    return {'version': VERSION, 'links': links, 'svgs': len(svgs), 'progress': progress(rows)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('progress')
    sub.add_parser('validate')
    p = sub.add_parser('ci'); p.add_argument('file'); p.add_argument('repo'); p.add_argument('sha')
    a = parser.parse_args(argv)
    try:
        if a.command == 'progress':
            print(render(load(Path(a.root) / 'docs/phases.json')), end='')
        elif a.command == 'validate':
            print(json.dumps(validate(a.root), sort_keys=True))
        else:
            print(json.dumps(ci_receipt(load(a.file), a.repo, a.sha), sort_keys=True))
        return 0
    except (ValueError, OSError, TypeError, ET.ParseError, RecursionError) as e:
        parser.exit(2, 'Docs SDK: ' + str(e) + '\n')


if __name__ == '__main__':
    raise SystemExit(main())
