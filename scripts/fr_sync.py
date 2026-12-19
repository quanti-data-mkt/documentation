#!/usr/bin/env python3
"""Keep the French variant (fr/) consistent with the English documentation.

The French pages live in fr/, with the same file paths as the English ones.
Only part of the documentation is translated, so:

    python3 scripts/fr_sync.py          # fix the links of the French pages
    python3 scripts/fr_sync.py --check  # exit 1 if a link is wrong or a page is stale

Links: a French page links to its French neighbours with a relative path. When
the target is not translated yet, the link becomes the public URL of the English
page (from reference/page-urls.json). When a page gets translated later, running
the script again turns those URLs back into relative links.

Stale pages: a French page is stale when its English source has a commit more
recent than its own last commit.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FR = os.path.join(ROOT, 'fr')
URLS = {path: url for path, url in json.load(open(os.path.join(ROOT, 'reference', 'page-urls.json'))).items()
        if isinstance(url, str)}
BY_URL = {url: path for path, url in URLS.items()}

# [text](target) and href="target"; target may carry an #anchor.
LINK = re.compile(r'(\]\(|href=")([^)"\s]+?)(#[^)"\s]*)?([)"])')


def french_pages():
    for folder, dirs, files in os.walk(FR):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for name in files:
            if name.endswith('.md') and name != 'SUMMARY.md':
                yield os.path.join(folder, name)


def fix_links(page):
    """Return the page content with its links fixed."""
    here = os.path.dirname(page)

    def swap(match):
        opener, target, anchor, closer = match.group(1), match.group(2), match.group(3) or '', match.group(4)
        if target in BY_URL:
            # English URL: back to a relative link if the page is now translated.
            rel = BY_URL[target]
            if os.path.exists(os.path.join(FR, rel)):
                target = os.path.relpath(os.path.join(FR, rel), here)
        elif target.endswith('.md') and '://' not in target:
            # Relative link: to the English URL if the page is not translated.
            path = os.path.normpath(os.path.join(here, target))
            rel = os.path.relpath(path, FR)
            if not os.path.exists(path) and rel in URLS:
                target = URLS[rel]
        return f'{opener}{target}{anchor}{closer}'

    return LINK.sub(swap, open(page).read())


def last_commit(path):
    out = subprocess.run(['git', 'log', '-1', '--format=%ct', '--', path],
                         cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return int(out) if out else 0


def main():
    check = '--check' in sys.argv
    problems = []
    for page in french_pages():
        rel = os.path.relpath(page, FR)
        fixed = fix_links(page)
        if fixed != open(page).read():
            if check:
                problems.append(f'links to fix: fr/{rel}')
            else:
                open(page, 'w').write(fixed)
                print(f'links fixed: fr/{rel}')
        for target in re.findall(r'(?:\]\(|href=")([^)"\s#]+\.md)', fixed):
            if '://' not in target and not os.path.exists(os.path.join(os.path.dirname(page), target)):
                problems.append(f'broken link in fr/{rel}: {target}')
        source = os.path.join(ROOT, rel)
        if not os.path.exists(source):
            problems.append(f'no English source for fr/{rel}')
        elif last_commit(rel) > last_commit(os.path.join('fr', rel)) > 0:
            problems.append(f'stale: fr/{rel} is older than {rel}')
    for problem in problems:
        print(problem)
    if check and problems:
        sys.exit(1)
    if not problems:
        print('French variant is consistent.')


if __name__ == '__main__':
    main()
