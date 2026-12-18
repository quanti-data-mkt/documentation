#!/usr/bin/env python3
"""Keep the French variant (fr/) consistent with the English documentation.

The French pages live in fr/, with the same file paths as the English ones.
Only part of the documentation is translated, so:

    python3 scripts/fr_sync.py          # fix the links of the French pages
    python3 scripts/fr_sync.py --check  # exit 1 if a link is wrong or a page is stale
    python3 scripts/fr_sync.py --reviewed connectors/x.md [...]
                                        # the English change needs no translation

Links: a French page links to its French neighbours with a relative path. When
the target is not translated yet, the link becomes the public URL of the English
page (from reference/page-urls.json). When a page gets translated later, running
the script again turns those URLs back into relative links.

Stale pages: a French page is stale when its English source has a commit more
recent than its own last commit. A change that needs no translation (a typo in
the English text) is acknowledged with --reviewed: the content of the English
page is recorded in reference/fr-reviewed.json, and the page is no longer stale
until the English page changes again.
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
REVIEWED = os.path.join(ROOT, 'reference', 'fr-reviewed.json')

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


def content_hash(rel):
    """Git hash of the English page as it is on disk."""
    return subprocess.run(['git', 'hash-object', '--', rel],
                          cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def load_reviewed():
    return json.load(open(REVIEWED)) if os.path.exists(REVIEWED) else {}


def mark_reviewed(paths):
    reviewed = load_reviewed()
    for rel in paths:
        if not os.path.exists(os.path.join(FR, rel)):
            sys.exit(f'no French page for {rel}')
        reviewed[rel] = content_hash(rel)
        print(f'reviewed: {rel}')
    with open(REVIEWED, 'w') as out:
        json.dump(dict(sorted(reviewed.items())), out, indent=2)
        out.write('\n')


def is_stale(rel, reviewed):
    """English page committed after the French one, and not acknowledged since."""
    return (last_commit(rel) > last_commit(os.path.join('fr', rel)) > 0
            and reviewed.get(rel) != content_hash(rel))


def check_page(page, check, reviewed):
    """Fix the links of one French page (unless check) and return its problems."""
    rel = os.path.relpath(page, FR)
    problems = []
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
    if not os.path.exists(os.path.join(ROOT, rel)):
        problems.append(f'no English source for fr/{rel}')
    elif is_stale(rel, reviewed):
        problems.append(f'stale: fr/{rel} is older than {rel}'
                        f' (translate, or: fr_sync.py --reviewed {rel})')
    return problems


def main():
    if '--reviewed' in sys.argv:
        paths = sys.argv[sys.argv.index('--reviewed') + 1:]
        if not paths:
            sys.exit('usage: fr_sync.py --reviewed <English path> [...]')
        mark_reviewed(paths)
        return
    check = '--check' in sys.argv
    reviewed = load_reviewed()
    problems = []
    for page in french_pages():
        problems += check_page(page, check, reviewed)
    for problem in problems:
        print(problem)
    if check and problems:
        sys.exit(1)
    if not problems:
        print('French variant is consistent.')


if __name__ == '__main__':
    main()
