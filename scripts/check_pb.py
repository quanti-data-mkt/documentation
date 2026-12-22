#!/usr/bin/env python3
"""Check a translation file of pre-built report texts.
Usage: python3 scripts/check_pb.py <input list .json> <output dict .json>"""
import json, re, sys
src = json.load(open(sys.argv[1]))
try:
    out = json.load(open(sys.argv[2]))
except Exception as e:
    print('output is not valid JSON:', e); sys.exit(1)
bad = 0
missing = [s for s in src if s not in out]
extra = [k for k in out if k not in set(src)]
if missing: print(f'{len(missing)} text(s) missing, first: {missing[:3]}'); bad += len(missing)
if extra: print(f'{len(extra)} key(s) not in the input (keys must be copied exactly): {extra[:3]}'); bad += len(extra)
for en, fr in out.items():
    if en not in set(src): continue
    probs = []
    if not fr.strip(): probs.append('empty')
    if re.search('[—–]', fr) or ' -- ' in fr: probs.append('long dash')
    if sorted(re.findall(r'`[^`]+`', en)) != sorted(re.findall(r'`[^`]+`', fr)): probs.append('inline code differs')
    if re.search(r'\bQuanti\b(?!:)|QUANTI(?![:\w])', re.sub(r'`[^`]*`|https?://\S+', '', fr)): probs.append('brand without colon')
    if fr == en and re.search(r'[a-z]{4,} [a-z]{4,} [a-z]{4,}', en): probs.append('left in English')
    if len(en) > 40 and not 0.75 < len(fr) / len(en) < 1.8: probs.append(f'length ratio {len(fr)/len(en):.2f}')
    if probs:
        bad += 1
        if bad <= 40: print(f'- {en[:70]!r}: {", ".join(probs)}')
print(f'{len(out)} translated, {bad} problem(s)')
