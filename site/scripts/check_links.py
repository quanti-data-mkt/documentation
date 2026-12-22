#!/usr/bin/env python3
"""Check the built /learn site before it is published.

    python3 site/scripts/check_links.py site/dist

Fails (exit 1) on:
- a link to a page or a file of the site that does not exist;
- a link still pointing to a .md file (its target is not a published page);
- a link to an anchor that no heading of the target page carries;
- a link of the pre-built reports menu that leads nowhere;
- a column list of a pre-built report left folded.
"""
import html
import pathlib
import re
import sys
from urllib.parse import unquote

BASE = '/learn'


def address(dist, file):
    rel = file.relative_to(dist).as_posix()
    if rel == 'index.html':
        return BASE
    if rel.endswith('/index.html'):
        return f'{BASE}/{rel[:-len("/index.html")]}'
    return f'{BASE}/{rel[:-len(".html")]}'


def main(dist):
    dist = pathlib.Path(dist)
    pages = {address(dist, f): f.read_text(encoding='utf-8') for f in dist.rglob('*.html')}
    ids = {url: set(re.findall(r'\sid="([^"]+)"', text)) for url, text in pages.items()}
    problems = []

    for url, text in pages.items():
        for path, anchor in re.findall(r'href="(/learn[^"#?]*)(?:#([^"]*))?"', text):
            target = path.rstrip('/') or BASE
            if target not in pages:
                # A file (image, attachment, script): it must be in the build.
                if not (dist / unquote(target[len(BASE) + 1:])).is_file():
                    problems.append(f'missing  {url} -> {path}')
            elif anchor and unquote(html.unescape(anchor)) not in ids[target]:
                problems.append(f'anchor   {url} -> {path}#{anchor}')
        # The import turns a link to a published page into a /learn address:
        # a .md left in the page means the target is not published.
        for path in re.findall(r'href="([^":#?]+\.md)(?:#[^"]*)?"', text):
            problems.append(f'source   {url} -> {path}')

        if '<div class="q-reports' in text:
            menu = text[text.index('<div class="q-reports'):]
            menu = menu[:menu.index('<h2')] if '<h2' in menu else menu[:20000]
            for anchor in re.findall(r'href="#([^"]+)"', menu):
                if unquote(html.unescape(anchor)) not in ids[url]:
                    problems.append(f'menu     {url} #{anchor}')
        for summary in re.findall(r'<details(?![^>]*\sopen)[^>]*>\s*<summary>([^<]*)</summary>', text):
            if summary.strip() in ('Columns', 'Colonnes'):
                problems.append(f'folded   {url}')

    print(f'{len(pages)} pages checked, {len(problems)} problem(s)')
    for problem in sorted(set(problems)):
        print(' ', problem)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'site/dist'))
