#!/usr/bin/env python3
"""Check reference/help-map.json: every help key must open on real content.

The QUANTI: app shows a "?" for every key of the manifest and opens the section
it points to. A key whose page or section is gone still shows its "?", which
then opens on nothing: nobody notices. Run before publishing:

    python3 scripts/check_help_map.py   # exit 1 if a key is dead

A key is dead when:
- its page does not exist, or is a bare heading (under 200 characters);
- its page is not in SUMMARY.md, so it is not on www.quanti.io/learn and the
  "full documentation" link of the help panel leads to a 404;
- its section is not found. Same rules as the resolver of the app and of the
  internal MCP (apps/mcp-internal/go/internal/help/help.go, Resolve):
    `step:Title`  a GitBook step whose first line is `**Title**` or `#### Title`;
    `Title`       a heading equal to Title, or starting with "Title —" / "Title -".

Classic cause: an edit that changes a heading (GitBook writes `account\\_description`
for `account_description`). Change the heading back, or the key in the manifest.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(ROOT, 'reference', 'help-map.json')
URLS = os.path.join(ROOT, 'reference', 'page-urls.json')
MIN_PAGE = 200

HEADING = re.compile(r'^(#{1,6})\s+(.*)$')
STEP = re.compile(r'\{%\s*step\s*%\}(.*?)\{%\s*endstep\s*%\}', re.S)


def step_title(block):
    for line in block.split('\n'):
        t = line.strip()
        if not t:
            continue
        if t.startswith('**') and t.endswith('**') and len(t) > 4:
            return t.strip('*').strip()
        m = HEADING.match(t)
        return m.group(2).strip() if m else ''
    return ''


def resolves(page, selector):
    if not selector:
        return True
    if selector.startswith('step:'):
        want = selector[len('step:'):].strip()
        return any(step_title(b) == want for b in STEP.findall(page))
    for line in page.split('\n'):
        m = HEADING.match(line)
        if not m:
            continue
        txt = m.group(2).strip()
        if txt == selector or txt.startswith(selector + ' —') or txt.startswith(selector + ' -'):
            return True
    return False


def main():
    keys = json.load(open(MAP, encoding='utf-8'))
    published = json.load(open(URLS, encoding='utf-8'))
    dead = []
    for key, locator in sorted(keys.items()):
        if key.startswith('_') or not isinstance(locator, str):
            continue
        path, _, selector = locator.partition('#')
        full = os.path.join(ROOT, path)
        if not os.path.isfile(full):
            dead.append(f'{key}: page not found: {path}')
            continue
        body = open(full, encoding='utf-8').read()
        if len(body.strip()) < MIN_PAGE:
            dead.append(f'{key}: page almost empty: {path}')
        elif path not in published:
            dead.append(f'{key}: page not in SUMMARY.md (not on /learn): {path}')
        elif not resolves(body, selector):
            dead.append(f'{key}: section not found: {locator}')
    for line in dead:
        print(line)
    print(f'{len(keys)} help keys checked, {len(dead)} dead.')
    return 1 if dead else 0


if __name__ == '__main__':
    sys.exit(main())
