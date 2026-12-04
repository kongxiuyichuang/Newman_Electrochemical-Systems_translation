# -*- coding: utf-8 -*-
"""Static and build checks for the released translation package.

usage:
    python verification/run_checks.py            # run all checks
    python verification/checks.py --manifest     # (re)write MANIFEST.sha256
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZH = os.path.join(ROOT, 'translated_zh')
RES = os.path.join(ROOT, 'verification', 'results')

BAD = [
    (r'\\text\{[^{}]*\\text\{', 'nested \\text{...\\text{...}}'),
    (r'\\qquad', '\\qquad (converter prints "qquad")'),
    (r'\\cdots', '\\cdots (converter prints "cdots")'),
    (r'\\left\s+[\[\{\(]', '\\left followed by a space'),
    (r'\\right\s+[\]\}\)]', '\\right followed by a space'),
    (r'(?m)^\$\$[ \t]*\n[ \t]*\$\$[ \t]*$', 'empty display block'),
    (r'\\begin\{aligned\}[\s\S]{0,600}?\\vmat', 'matrix environment inside aligned'),
    (r'\\mathrm\{[^{}]*\\mathrm\{', 'nested \\mathrm'),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def manifest_files():
    pats = ['README.md', 'LICENSE*', 'NOTICE.md', 'requirements.txt',
            'electrochemistry_glossary.json',
            'docs/*.md', 'scripts/*.py', 'translated_zh/*.md', 'images/*.png',
            'extracted_en/*.md', 'reports/**/*', 'samples/*.pdf', 'book/*.pdf']
    out = []
    for p in pats:
        out += [f for f in glob.glob(os.path.join(ROOT, p), recursive=True)
                if os.path.isfile(f)]
    return sorted(set(out))


def write_manifest():
    os.makedirs(RES, exist_ok=True)
    lines = []
    for f in manifest_files():
        rel = os.path.relpath(f, ROOT).replace('\\', '/')
        lines.append(f'{sha256(f)}  {rel}')
    p = os.path.join(ROOT, 'MANIFEST.sha256')
    open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    return {'files': len(lines), 'manifest': p}


def check_manifest():
    p = os.path.join(ROOT, 'MANIFEST.sha256')
    if not os.path.exists(p):
        return {'status': 'SKIP', 'detail': 'MANIFEST.sha256 not found'}
    bad, n = [], 0
    for line in open(p, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        digest, rel = line.split('  ', 1)
        n += 1
        f = os.path.join(ROOT, rel)
        if not os.path.exists(f):
            bad.append(f'missing: {rel}')
        elif sha256(f) != digest:
            bad.append(f'changed: {rel}')
    return {'status': 'PASS' if not bad else 'FAIL', 'checked': n, 'problems': bad[:20]}


def check_markdown():
    problems, warnings = [], []
    stats = {'chapters': 0, 'displays': 0, 'tags': 0, 'images': 0}
    for f in sorted(glob.glob(os.path.join(ZH, '*_zh.md'))):
        name = os.path.basename(f)
        t = open(f, encoding='utf-8').read()
        stats['chapters'] += 1
        stats['displays'] += t.count('$$') // 2
        stats['tags'] += len(re.findall(r'\\tag\{', t))
        if t.count('$$') % 2:
            problems.append(f'{name}: odd number of $$ delimiters')
        for idx, b in enumerate(re.split(r'\n\s*\n', t)):
            s = b.strip()
            if not s:
                continue
            if s.startswith('$$'):
                if s.count('$$') % 2 or not s.endswith('$$'):
                    problems.append(f'{name}: display block {idx} not closed by $$')
            elif s.count('$') % 2:
                problems.append(f'{name}: unbalanced inline $ in paragraph {idx}')
        for pat, desc in BAD:
            for m in re.finditer(pat, t):
                problems.append(f'{name}: {desc} @{m.start()}')
        tags = re.findall(r'\\tag\{([^}]+)\}', t)
        dup = sorted({x for x in tags if tags.count(x) > 1})
        if dup:
            problems.append(f'{name}: duplicate tags {dup}')
        for m in re.finditer(r'!\[[^\]]*\]\((images/[^)]+)\)', t):
            stats['images'] += 1
            if not os.path.exists(os.path.join(ROOT, m.group(1))):
                problems.append(f'{name}: missing image {m.group(1)}')
    return {'status': 'PASS' if not problems else 'FAIL', 'stats': stats,
            'problems': problems[:40], 'warnings': warnings[:20]}


def check_build():
    if os.environ.get('SKIP_BUILD'):
        return {'status': 'SKIP', 'detail': 'SKIP_BUILD set'}
    script = os.path.join(ROOT, 'scripts', 'build_pdf.py')
    if not os.path.exists(script):
        return {'status': 'SKIP', 'detail': 'scripts/build_pdf.py not found'}
    try:
        r = subprocess.run([sys.executable, '-u', script, '--chapter', 'ch13'],
                           cwd=ROOT, capture_output=True, text=True, timeout=900)
    except Exception as exc:  # noqa: BLE001
        return {'status': 'FAIL', 'detail': str(exc)}
    pdf = os.path.join(ROOT, 'build', 'chapters_pdf', 'ch13_zh.pdf')
    if r.returncode != 0:
        return {'status': 'FAIL', 'stderr': r.stderr[-800:]}
    if not os.path.exists(pdf):
        return {'status': 'FAIL', 'detail': 'build/chapters_pdf/ch13_zh.pdf not produced'}
    pages = None
    try:
        import pymupdf
        pages = len(pymupdf.open(pdf))
    except Exception:  # noqa: BLE001
        pass
    return {'status': 'PASS', 'pdf': 'build/chapters_pdf/ch13_zh.pdf', 'pages': pages,
            'stdout': r.stdout.strip().splitlines()[-3:]}


def run():
    os.makedirs(RES, exist_ok=True)
    results = {
        'manifest': check_manifest(),
        'markdown': check_markdown(),
        'build': check_build(),
    }
    status = 'PASS' if all(v.get('status') in ('PASS', 'SKIP') for v in results.values()) else 'FAIL'
    results['overall'] = status
    js = os.path.join(RES, 'latest.json')
    open(js, 'w', encoding='utf-8', newline='\n').write(
        json.dumps(results, ensure_ascii=False, indent=2) + '\n')

    lines = ['# Verification results', '', f'- overall: **{status}**', '']
    for name in ('manifest', 'markdown', 'build'):
        v = results[name]
        lines.append(f'## {name}: {v.get("status")}')
        for k, val in v.items():
            if k == 'status':
                continue
            if isinstance(val, list) and val:
                lines.append(f'- {k}:')
                lines += [f'  - {x}' for x in val]
            elif val not in (None, [], {}):
                lines.append(f'- {k}: `{val}`')
        lines.append('')
    md = os.path.join(RES, 'latest.md')
    open(md, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    print(f'overall {status}; report -> {md}')
    return results


if __name__ == '__main__':
    if '--manifest' in sys.argv:
        print(write_manifest())
    else:
        run()
