#!/usr/bin/env python3
"""Convert GitBook pages of this repository into Starlight pages (prototype).

    python3 site/scripts/import_gitbook.py

Reads the English pages at the repository root and the French pages in fr/,
writes .mdx files into site/src/content/docs/ and copies the images they use
into site/public/assets/. Only the pages listed in PAGES are converted; a link
to any other page points to its current address on docs.quanti.io. A page with
no French version is skipped: Starlight then serves the English one under /fr.
"""
import json
import os
import re
import shutil

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SITE)
DOCS = os.path.join(SITE, 'src', 'content', 'docs')
PUBLIC = os.path.join(SITE, 'public', 'assets')
BASE = '/learn'

PAGES = [
    'README.md', 'get-started/README.md', 'track/README.md', 'track/use-cases/README.md',
    'track/use-cases/bid-on-margin-google-ads.md', 'connect/README.md', 'store/README.md',
    'activate/README.md', 'ask-ai/README.md',
    'concepts/README.md', 'concepts/connected-account.md', 'concepts/data-source.md', 'concepts/project.md',
    'concepts/project-roles.md', 'concepts/data-refresh.md', 'concepts/real-time-analytics.md',
    'concepts/pre-built-report.md', 'concepts/extra-analytics-capacity.md', 'concepts/semantic-layer.md',
    'concepts/mmm.md',
]
# Pages replaced by a generated one (see import_use_cases.py): source file -> address in the site.
MOVED = {'concepts/use-case.md': 'ask-ai/use-cases'}
URLS = {k: v for k, v in json.load(open(os.path.join(ROOT, 'reference', 'page-urls.json'))).items()
        if isinstance(v, str)}
HERO = {
    'en': ('From marketing data to business outcomes. With confidence.',
           'The 360° marketing data infrastructure your team and AI can trust.', 'Get started', 'Book a demo'),
    'fr': ('Des données marketing aux résultats business. En toute confiance.',
           "L'infrastructure data-marketing 360° à laquelle votre équipe et votre IA peuvent se fier.",
           'Bien démarrer', 'Demander une démo'),
}


def slug(path):
    path = re.sub(r'(^|/)README\.md$', '', path)
    return re.sub(r'\.md$', '', path)


def titles(src):
    """{file: (long title, short label)} from a SUMMARY.md."""
    out = {}
    for m in re.finditer(r'\[(.+?)\]\((\S+?\.md)(?:\s+"(.*?)")?\)', open(os.path.join(src, 'SUMMARY.md')).read()):
        out[m.group(2)] = (m.group(1).replace('\\', ''), m.group(3) or m.group(1).replace('\\', ''))
    return out


class Page:
    def __init__(self, lang, rel):
        self.lang, self.rel = lang, rel
        self.src = ROOT if lang == 'en' else os.path.join(ROOT, 'fr')
        self.prefix = BASE + ('/fr' if lang == 'fr' else '')
        self.imports = set()

    # ---- addresses
    def link(self, target):
        if '://' in target or target.startswith(('#', 'mailto:')):
            return target
        target, _, anchor = target.partition('#')
        path = os.path.normpath(os.path.join(os.path.dirname(self.rel), target))
        if os.path.isdir(os.path.join(self.src, path)):
            path = os.path.normpath(os.path.join(path, 'README.md'))
        if path in MOVED:
            url = f'{self.prefix}/{MOVED[path]}'
        elif path in PAGES:
            # No trailing slash: Webflow strips it on www.quanti.io (301).
            url = f'{self.prefix}/{slug(path)}'.replace('//', '/').rstrip('/')
        else:
            url = URLS.get(path, target)
        return url + ('#' + anchor if anchor else '')

    def image(self, src):
        if '.gitbook/assets/' not in src:
            return src
        name = src.split('.gitbook/assets/')[1]
        dest = os.path.join(PUBLIC, self.lang)
        os.makedirs(dest, exist_ok=True)
        shutil.copy(os.path.join(self.src, '.gitbook', 'assets', name), dest)
        return f'{BASE}/assets/{self.lang}/{name}'

    # ---- blocks
    def cards(self, match):
        table = match.group(0)
        cover = 'data-card-cover' in table
        rows = re.findall(r'<tr>(.*?)</tr>', table.split('<tbody>')[1], re.S)
        out = []
        for row in rows:
            cells = re.findall(r'<td>(.*?)</td>', row, re.S)
            href = lambda cell: (re.search(r'href="(.*?)"', cell) or [None, ''])[1]
            if cover:
                title, desc, img, target = cells[0], cells[1], href(cells[2]), href(cells[3])
                dark = next((href(c) for c in reversed(cells[4:]) if href(c)), '')
                attrs = f' cover="{self.image(img)}"' + (f' coverDark="{self.image(dark)}"' if dark else '')
            else:
                icon, title, desc, target = cells[0], cells[1], cells[2], href(cells[3])
                src = re.search(r'<img src="(.*?)"', icon)
                attrs = f' icon="{self.image(src.group(1))}"' if src else ''
            title = re.sub(r'</?strong>', '', title)
            out.append(f'<QCard title="{esc(title)}" description="{esc(desc)}" href="{self.link(target)}"{attrs} />')
        self.imports.update(['QCard', 'QGrid'])
        cols = 3 if len(rows) != 2 and len(rows) != 4 else 2
        return f'<QGrid cols={{{cols}}}>\n' + '\n'.join(out) + '\n</QGrid>'

    def steps(self, match):
        items = []
        for i, body in enumerate(re.findall(r'{% step %}\n(.*?)\n{% endstep %}', match.group(1), re.S), 1):
            head, _, rest = body.strip().partition('\n')
            rest = '\n'.join(('   ' + line if line else '') for line in rest.strip().split('\n'))
            items.append(f'{i}. **{head.lstrip("# ")}**\n\n{rest}')
        self.imports.add('Steps')
        return '<Steps>\n\n' + '\n\n'.join(items) + '\n\n</Steps>'

    def convert(self):
        text = open(os.path.join(self.src, self.rel)).read()
        front, body = '', text
        if text.startswith('---\n'):
            front, body = text[4:].split('\n---\n', 1)
        desc = re.search(r'^description:\s*(.+)$', front, re.M)
        long, short = TITLES[self.lang].get(self.rel, ('', ''))
        body = re.sub(r'^\s*# .*\n', '', body, count=1)

        body = re.sub(r'<table data-view="cards">.*?</table>', self.cards, body, flags=re.S)
        body = re.sub(r'{% stepper %}\n(.*?)\n{% endstepper %}', self.steps, body, flags=re.S)
        body = re.sub(r'{% hint style="\w+" %}\n(.*?)\n{% endhint %}', r':::note\n\1\n:::', body, flags=re.S)
        body = re.sub(r'{% columns %}', '<div class="q-columns">', body)
        body = re.sub(r'{% column .*? %}', '<div>\n', body)
        body = re.sub(r'{% endcolumn %}', '\n</div>', body)
        body = re.sub(r'{% endcolumns %}', '</div>', body)
        body = re.sub(r'<i class="fa-[^"]*">:[^:]*:</i>\s*', '', body)

        def picture(m):
            self.imports.add('ThemedImage')
            return f'<ThemedImage light="{self.image(m.group(2))}" dark="{self.image(m.group(1))}" alt="{esc(m.group(3))}" />'
        body = re.sub(r'<figure><picture><source srcset="(.*?)"[^>]*><img src="(.*?)" alt="(.*?)"></picture>'
                      r'<figcaption></figcaption></figure>', picture, body)
        body = re.sub(r'<div align="left"><figure><img src="(.*?)" alt="(.*?)" width="48"><figcaption></figcaption></figure></div>',
                      lambda m: f'<img class="q-product-icon" src="{self.image(m.group(1))}" alt="{esc(m.group(2))}" />', body)

        def button(m):
            self.imports.add('LinkButton')
            return f'<LinkButton href="{self.link(m.group(1))}" variant="{m.group(2)}">{m.group(3)}</LinkButton>'
        body = re.sub(r'<a href="([^"]*)" class="button (primary|secondary)">(.*?)</a>', button, body)
        body = re.sub(r'\]\(([^)\s]+)\)', lambda m: f']({self.link(m.group(1))})', body)

        head = ['---', f'title: "{esc(long)}"']
        if desc:
            head.append(f'description: {desc.group(1)}')
        if self.rel == 'README.md':
            headline, tagline, start, demo = HERO[self.lang]
            head[1] = 'title: "QUANTI:"'
            head += ['template: splash', 'hero:', f'  title: "{headline}"', f'  tagline: "{tagline}"', '  actions:',
                     f'    - text: {start}', f'      link: {self.prefix}/get-started', '      icon: right-arrow',
                     f'    - text: {demo}', '      link: https://www.quanti.io/contact', '      variant: minimal']
            body = body.split('\n\n', 1)[1] if body.lstrip().startswith(('QUANTI:', 'QUANTI: ')) else body
        else:
            head += ['sidebar:', f'  label: "{esc(short)}"']
            if 'ThemedImage' in self.imports:
                head.append('tableOfContents: false')
        head.append('---')

        local = {'QCard', 'QGrid', 'ThemedImage'} & self.imports
        star = self.imports - local
        lines = []
        if star:
            lines.append(f"import {{ {', '.join(sorted(star))} }} from '@astrojs/starlight/components';")
        for name in sorted(local):
            lines.append(f"import {name} from '{os.path.relpath(os.path.join(SITE, 'src', 'components'), os.path.dirname(self.out()))}/{name}.astro';")
        return '\n'.join(head) + '\n\n' + '\n'.join(lines) + '\n\n' + body.strip() + '\n'

    def out(self):
        name = slug(self.rel)
        folder = os.path.join(DOCS, 'fr' if self.lang == 'fr' else '', name)
        if self.rel.endswith('README.md'):
            return os.path.join(folder, 'index.mdx')
        return folder + '.mdx'


def esc(text):
    return text.replace('"', '&quot;')


TITLES = {'en': titles(ROOT), 'fr': titles(os.path.join(ROOT, 'fr'))}


def main():
    for lang in ('en', 'fr'):
        for rel in PAGES:
            page = Page(lang, rel)
            if not os.path.exists(os.path.join(page.src, rel)):
                continue  # not translated yet: Starlight shows the English page
            content = page.convert()
            os.makedirs(os.path.dirname(page.out()), exist_ok=True)
            open(page.out(), 'w').write(content)
            print(os.path.relpath(page.out(), SITE))


if __name__ == '__main__':
    main()
