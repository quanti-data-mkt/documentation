#!/usr/bin/env python3
"""Compare a French page with its English source: same structure, nothing lost.
Usage: python3 scripts/check_fr.py <file listing paths, one per line>   (paths relative to the repo)"""
import re, sys, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def strip_code(t):
    return re.sub(r'```.*?```', '', t, flags=re.S)

def facts(t):
    body = strip_code(t)
    return {
        'gitbook tags ({% ... %})': [re.sub(r'\s+', ' ', x) for x in re.findall(r'\{%\s*(.*?)\s*%\}', t)],
        'code blocks': re.findall(r'```.*?```', t, flags=re.S),
        'table lines': len(re.findall(r'^\|', body, flags=re.M)),
        'headings': [len(h) for h in re.findall(r'^(#{1,6}) ', body, flags=re.M)],
        'images': sorted(re.findall(r'(?:src|srcset)="([^"]+)"', body) + re.findall(r'!\[[^\]]*\]\(([^)\s]+)', body)),
        'link targets': sorted(x.split('#')[0] for x in re.findall(r'\]\(([^)\s]+)', body) + re.findall(r'href="([^"]+)"', body) if not x.startswith('#')),
        'inline code': collections.Counter(re.findall(r'`[^`\n]+`', body)),
        'list items': len(re.findall(r'^\s*(?:[*-]|\d+\.) ', body, flags=re.M)),
        'html rows (<tr>)': body.count('<tr'),
    }

bad = 0
for rel in open(sys.argv[1]).read().split():
    en, fr = os.path.join(ROOT, rel), os.path.join(ROOT, 'fr', rel)
    if not os.path.exists(fr):
        print(f'MISSING  fr/{rel}'); bad += 1; continue
    a, b = facts(open(en).read()), facts(open(fr).read())
    probs = []
    for k in a:
        if a[k] != b[k]:
            if k == 'inline code':
                d = (a[k] - b[k]) + (b[k] - a[k])
                probs.append(f'{k}: differs for {list(d)[:6]}')
            elif isinstance(a[k], list):
                probs.append(f'{k}: {len(a[k])} in English, {len(b[k])} in French' if len(a[k]) != len(b[k]) else f'{k}: same count, different content')
            else:
                probs.append(f'{k}: {a[k]} in English, {b[k]} in French')
    text = strip_code(open(fr).read())
    if re.search('[—–]', text): probs.append('long dash (— or –) found: forbidden')
    if re.search(r'QUANTI(?![:\w.-])', re.sub(r'\([^)]*\)|"[^"]*"', '', text)): probs.append('"QUANTI" written without its colon')
    if re.search(r'\bQuanti\b(?!:)', re.sub(r'\([^)]*\)|"[^"]*"|`[^`]*`', '', text)): probs.append('"Quanti" found: write QUANTI:')
    ratio = len(open(fr).read()) / max(1, len(open(en).read()))
    if not 0.9 < ratio < 1.45: probs.append(f'length ratio {ratio:.2f} (expected 1.0 to 1.3)')
    if probs:
        bad += 1; print(f'CHECK    fr/{rel}'); [print('   - ' + p) for p in probs]
    else:
        print(f'ok       fr/{rel}')
print(f'\n{bad} file(s) to look at')
