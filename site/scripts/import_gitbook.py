#!/usr/bin/env python3
"""Convert the GitBook pages of this repository into Starlight pages (prototype).

    python3 site/scripts/import_gitbook.py

Reads SUMMARY.md, the English pages at the repository root and the French pages
in fr/. Writes .mdx files into site/src/content/docs/, copies the images and
files they use into site/public/assets/, and writes the sidebar (same tree as
SUMMARY.md) into site/src/sidebar.json, read by astro.config.mjs.

A page keeps the address it has on docs.quanti.io (reference/page-urls.json),
under /learn. A page with no French version is skipped: Starlight then serves
the English one under /learn/fr. The Ask AI use cases are generated at the end
by import_use_cases.py.

The home page is built here too: hero, search, "What's new" (the pages added
or edited last, read from the git history into site/src/whats-new.json),
"Get started" with the demo request, then the product cards of README.md.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
from datetime import date, timedelta
from urllib.parse import quote, unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import import_use_cases  # noqa: E402

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SITE)
DOCS = os.path.join(SITE, 'src', 'content', 'docs')
PUBLIC = os.path.join(SITE, 'public', 'assets')
BASE = '/learn'
ORIGIN = 'https://docs.quanti.io/'

URLS = {k: v for k, v in json.load(open(os.path.join(ROOT, 'reference', 'page-urls.json'))).items()
        if isinstance(v, str)}
# Pages replaced by a generated one (see import_use_cases.py): source file -> address in the site.
MOVED = {'concepts/use-case.md': import_use_cases.FOLDER}
# Home page: title and tagline of the hero, title above the product cards.
HERO = {
    'en': ('QUANTI: Documentation',
           'Setup guides, connector and destination reference, and ready-made use cases for the five QUANTI: products.',
           'Explore the products'),
    'fr': ('Documentation QUANTI:',
           "Guides de mise en place, référence des connecteurs et des destinations, et cas d'usage prêts à l'emploi "
           'pour les cinq produits QUANTI:.',
           'Explorer les produits'),
}
# "What's new" on the home page: how many pages, and what counts as noise.
NEWS_COUNT = 6
NEWS_BULK = 10      # a commit touching more pages than this is a reorganisation, not news
NEWS_FRESH = 30     # days during which an added page is still shown as new
HOME_BLOCKS = ('HomeSearch', 'WhatsNew', 'HomeStart')
HINTS = {'info': 'note', 'warning': 'caution', 'danger': 'danger', 'success': 'tip'}
# HTML tags the pages really use; any other "<word" is text (a placeholder such as <ID>).
HTML = {'a', 'img', 'strong', 'em', 'b', 'details', 'summary', 'mark', 'figure', 'figcaption', 'p', 'br', 'table',
        'thead', 'tbody', 'tr', 'th', 'td', 'i', 'div', 'code', 'picture', 'source', 'span', 'sup', 'sub', 'ul',
        'ol', 'li', 'u', 'pre', 'kbd'}


def address(rel):
    """Path of a page inside the site: '' for the home page."""
    if rel == 'README.md':
        return ''
    return MOVED.get(rel) or URLS[rel][len(ORIGIN):]


def summary(src):
    """Pages of a SUMMARY.md, in order: [(depth, file, long title, short label)]."""
    out = []
    for line in open(os.path.join(src, 'SUMMARY.md')):
        m = re.match(r'( *)\* \[(.+?)\]\((\S+?\.md)(?:\s+"(.*?)")?\)', line)
        if m:
            title = m.group(2).replace('\\', '')
            out.append((len(m.group(1)) // 2, m.group(3), title, m.group(4) or title))
    return out


def esc(text):
    return text.replace('"', '&quot;')


def lead(body, limit=155):
    """The first real paragraph of a page as plain text, cut at a sentence or a word."""
    for block in re.split(r'\n\s*\n', body):
        block = block.strip()
        if not block or re.match(r'[#<{|!>`\-*+]|\d+\.\s|:::', block):
            continue
        text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', block)
        text = re.sub(r'<[^>]+>|[*_`]|\\', '', text)
        text = ' '.join(text.split())
        if len(text) < 50:
            continue
        if len(text) <= limit:
            return text
        cut = text[:limit]
        stop = max(cut.rfind('. '), cut.rfind('? '), cut.rfind('! '))
        return cut[:stop + 1] if stop > 60 else cut[:cut.rfind(' ')].rstrip(',;:') + '…'
    return ''



def slug(text, seen):
    """Anchor of a heading, as Astro writes it (github-slugger), unique in the page."""
    text = re.sub(r'`([^`]*)`', r'\1', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'<[^>]+>|[*]', '', text).strip().lower()
    base = re.sub(r'[^\w\- ]', '', text).replace(' ', '-')
    anchor, n = base, 0
    while anchor in seen:
        n += 1
        anchor = f'{base}-{n}'
    seen.add(anchor)
    return anchor


_HEADINGS = {}


def headings(path):
    """Anchors of the headings of a source page, in order, as this site writes them."""
    if path not in _HEADINGS:
        try:
            text = open(os.path.join(ROOT, path), encoding='utf-8').read()
        except OSError:
            text = ''
        text = re.sub(r'^(```|~~~).*?^\1', '', text, flags=re.S | re.M)
        seen = set()
        _HEADINGS[path] = [slug(h, seen) for h in re.findall(r'^#{2,6} +(.+?) *#*$', text, re.M)]
    return _HEADINGS[path]


def anchor_in(path, anchor):
    """The anchor this site gives to a heading that a link names in another way:
    the way GitBook writes it (one hyphen where this site writes two), or, from a
    French page, the anchor of the English page (same heading, same position)."""
    anchors = headings(path)
    if not anchor or anchor in anchors:
        return anchor
    flat = {re.sub(r'-+', '-', a): a for a in anchors}
    if re.sub(r'-+', '-', anchor) in flat:
        return flat[re.sub(r'-+', '-', anchor)]
    if path.startswith('fr/'):
        english = headings(path[3:])
        found = anchor if anchor in english else {re.sub(r'-+', '-', a): a for a in english}.get(re.sub(r'-+', '-', anchor))
        if found and len(english) == len(anchors):
            return anchors[english.index(found)]
    return anchor


def reports(body, lang):
    """The pre-built reports of a connector page, made easy to find.

    A report is a third-level section that names its table on a line of its own
    ("Table: `deals`"). When a page has some, a summary of them, grouped by their
    section, is put before the first section, and their column lists are shown
    unfolded.
    """
    # Unfold the column lists: they are what a reader comes for.
    body = re.sub(r'<details>(\s*<summary>(?:Columns|Colonnes)</summary>)', r'<details open>\1', body)
    lines, seen, groups, group, current, code = body.split('\n'), set(), [], None, None, False
    first = None
    for i, line in enumerate(lines):
        if re.match(r'\s*(```|~~~)', line):
            code = not code
        if code:
            continue
        m = re.match(r'(#{2,6}) +(.+?)\s*$', line)
        if m:
            anchor = slug(m.group(2), seen)
            if len(m.group(1)) == 2:
                first = i if first is None else first
                group = [m.group(2), []]
                groups.append(group)
                current = None
            elif len(m.group(1)) == 3 and group:
                current = [m.group(2), anchor, None]
                group[1].append(current)
            continue
        t = re.match(r'Tables? ?: `([^`]+)`', line)
        if t and current and current[2] is None:
            current[2] = t.group(1)
    found = [(name, [r for r in items if r[2]]) for name, items in groups]
    found = [(name, items) for name, items in found if items]
    count = sum(len(items) for _, items in found)
    if count < 2 or first is None:
        return body
    title = 'Pre-built reports'
    parts = [f'<div class="q-reports not-content" role="navigation" aria-label="{title}">',
             f'<p class="q-reports-title">{title} <span class="q-reports-count">{count}</span></p>',
             '<div class="q-reports-groups">']
    for name, items in found:
        # One line per group: MDX reads a line that leaves a tag open as Markdown.
        links = ''.join(f'<li><a href="#{a}">{esc(label)}</a> <code>{esc(table)}</code></li>' for label, a, table in items)
        parts.append(f'<div class="q-reports-group"><p class="q-reports-name">{esc(name)}</p><ul>{links}</ul></div>')
    parts += ['</div>', '</div>', '']
    lines[first:first] = parts
    return '\n'.join(lines)


class Page:
    def __init__(self, lang, rel):
        self.lang, self.rel = lang, rel
        self.src = ROOT if lang == 'en' else os.path.join(ROOT, 'fr')
        self.prefix = BASE + ('/fr' if lang == 'fr' else '')
        self.imports = set()
        self.kept = []

    # ---- addresses
    def source(self, rel):
        """Path from the repository root of a page of this language."""
        return ('fr/' if self.lang == 'fr' else '') + rel

    def link(self, target):
        if target.rstrip('/') + '/' == ORIGIN or target.startswith(ORIGIN):
            return self.absolute(target)
        if target.startswith('#'):
            return '#' + anchor_in(self.source(self.rel), target[1:])
        if '://' in target or target.startswith(('mailto:', '/')):
            return target
        target, _, anchor = target.partition('#')
        path = os.path.normpath(os.path.join(os.path.dirname(self.rel), unquote(target)))
        if os.path.isdir(os.path.join(ROOT, path)):
            path = os.path.normpath(os.path.join(path, 'README.md'))
        anchor = anchor_in(self.source(path), unquote(anchor)) if anchor else anchor
        if path in MOVED or path in URLS:
            # No trailing slash: Webflow strips it on www.quanti.io (301).
            url = f'{self.prefix}/{address(path)}'.rstrip('/')
        else:
            url = target
        return url + ('#' + anchor if anchor else '')

    def absolute(self, target):
        """A link written with the full docs.quanti.io address, current or older, to its page here."""
        path, _, anchor = target[len(ORIGIN):].partition('#')
        path = path.strip('/')
        files = {v[len(ORIGIN):]: k for k, v in URLS.items()}
        old = path.replace('key-concepts/', 'data-management/', 1)
        rel = files.get(path) or next((f for f in (old + '.md', old + '/README.md') if f in URLS), None)
        if path and not rel:
            return target
        return f'{self.prefix}/{address(rel) if rel else ""}'.rstrip('/') + ('#' + anchor if anchor else '')

    def asset(self, src):
        if '.gitbook/assets/' not in src:
            return src
        name = unquote(src.split('.gitbook/assets/')[1])
        dest = os.path.join(PUBLIC, self.lang)
        os.makedirs(dest, exist_ok=True)
        for folder in (self.src, ROOT):
            source = os.path.join(folder, '.gitbook', 'assets', name)
            if os.path.exists(source):
                shutil.copy(source, dest)
                break
        return f'{BASE}/assets/{self.lang}/{quote(name)}'

    # ---- text that must not be touched: code
    def keep(self, match):
        text = match.group(0)
        # A Mermaid diagram is drawn in the browser by src/components/Mermaid.astro.
        # Its text goes in as a JavaScript string, so MDX reads none of it.
        diagram = re.match(r'([ \t]*)(?:```|~~~)mermaid[ \t]*\n(.*)\n[ \t]*(?:```|~~~)[ \t]*$', text, re.S)
        if diagram:
            source = textwrap.dedent(diagram.group(2))
            text = f'{diagram.group(1)}<pre class="mermaid not-content">{{{json.dumps(source)}}}</pre>'
        self.kept.append(text)
        return f'@@KEPT{len(self.kept) - 1}@@'

    def restore(self, body):
        def block(m):
            lines = self.kept[int(m.group(2))].split('\n')
            return '\n'.join(m.group(1) + line if line else line for line in lines)
        body = re.sub(r'^([ \t]*)@@KEPT(\d+)@@$', block, body, flags=re.M)
        return re.sub(r'@@KEPT(\d+)@@', lambda m: self.kept[int(m.group(1))], body)

    # ---- blocks
    def cards(self, match):
        table = match.group(0)
        heads = re.findall(r'<th(?![a-z])([^>]*)>', table.split('</thead>')[0])
        index = lambda mark: next((i for i, h in enumerate(heads) if mark in h), None)
        target, cover, dark = index('data-card-target'), index('data-card-cover '), index('data-card-cover-dark')
        if cover is None:
            cover = index('data-card-cover')
        shown = [i for i, h in enumerate(heads) if 'data-hidden' not in h]
        href = lambda cell: (re.search(r'(?:href|src)="(.*?)"', cell) or [None, ''])[1]
        out = []
        for row in re.findall(r'<tr>(.*?)</tr>', table.split('<tbody>')[1], re.S):
            cells = re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)
            cells += [''] * (len(heads) - len(cells))
            texts = [cells[i] for i in shown]
            attrs = ''
            if 'width="48"' in heads[shown[0]]:
                icon = href(texts.pop(0))
                attrs = f' icon="{self.asset(icon)}"' if icon else ''
            title = re.sub(r'<[^>]+>', '', texts[0]).strip()
            desc = re.sub(r'<[^>]+>', '', texts[1]).strip() if len(texts) > 1 else ''
            if cover is not None and href(cells[cover]):
                attrs += f' cover="{self.asset(href(cells[cover]))}"'
                if dark is not None and href(cells[dark]):
                    attrs += f' coverDark="{self.asset(href(cells[dark]))}"'
            link = self.link(href(cells[target])) if target is not None and href(cells[target]) else ''
            out.append(f'<QCard title="{esc(title)}" description="{esc(desc)}" href="{link}"{attrs} />')
        self.imports.update(['QCard', 'QGrid'])
        cols = 2 if len(out) in (2, 4) else 3
        return f'<QGrid cols=@@OPEN@@{cols}@@CLOSE@@>\n' + '\n'.join(out) + '\n</QGrid>'

    def steps(self, match):
        items = []
        for i, body in enumerate(re.findall(r'{% step %}(.*?){% endstep %}', match.group(1), re.S), 1):
            head, _, rest = body.strip().partition('\n')
            if head.startswith('#'):
                head = f'**{head.lstrip("# ").strip()}**'
            rest = '\n'.join(('   ' + line if line else '') for line in rest.strip().split('\n'))
            items.append(f'{i}. {head}\n\n{rest}'.rstrip())
        self.imports.add('Steps')
        return '<Steps>\n\n' + '\n\n'.join(items) + '\n\n</Steps>'

    def tabs(self, match):
        self.imports.update(['Tabs', 'TabItem'])
        items = re.findall(r'{% tab title="(.*?)" %}(.*?){% endtab %}', match.group(1), re.S)
        return '<Tabs>\n' + '\n'.join(f'<TabItem label="{esc(t)}">\n\n{b.strip()}\n\n</TabItem>' for t, b in items) + '\n</Tabs>'

    def convert(self, long, short):
        text = open(os.path.join(self.src, self.rel)).read()
        front, body = '', text
        if text.startswith('---\n'):
            front, body = text[4:].split('\n---\n', 1)
        desc = re.search(r'^description:[ \t]*(.*(?:\n[ \t]+.*)*)', front, re.M)
        desc = re.sub(r'\s+', ' ', re.sub(r'^(>-|\||>)\s*', '', desc.group(1))).strip() if desc else ''
        if len(desc) > 1 and desc[0] == desc[-1] and desc[0] in '\'"':
            desc = desc[1:-1].replace("''", "'")
        body = re.sub(r'^\s*# .*\n', '', body, count=1)
        body = reports(body, self.lang)
        # GitBook colours some headings with <mark>: its "blue" is a theme tint there,
        # a plain blue block here. Headings stand out on their own.
        body = re.sub(r'^(#{1,6} .*?)<mark[^>]*>(.*?)</mark>', r'\1\2', body, flags=re.M)
        # Search engines and link previews need a description: without one written
        # in the page, its first paragraph is used.
        desc = desc or lead(body)
        if self.rel == 'README.md':
            desc = HERO[self.lang][1]

        # Code is put aside, then text that MDX would read as an expression or a tag is neutralized.
        body = re.sub(r'^([ \t]*)(```|~~~).*?^[ \t]*\2[ \t]*$', self.keep, body, flags=re.S | re.M)
        body = re.sub(r'`[^`\n]+`', self.keep, body)
        body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
        body = re.sub(r'<(https?://[^>\s]+)>', r'[\1](\1)', body)
        # The documentation named by its bare address, in a sentence: it is this site now.
        body = re.sub(r'\[https://docs\.quanti\.io/?\]', f'[www.quanti.io{self.prefix}]', body)
        body = re.sub(r'(?<![\[(<"/\w.])https://docs\.quanti\.io/?(?![\w/#?-])',
                      f'[www.quanti.io{self.prefix}](https://www.quanti.io{self.prefix})', body)
        body = re.sub(r'{(?!%)', '&#123;', body)
        body = re.sub(r'(?<!%)}', '&#125;', body)
        body = re.sub(r'<(?!/?(?:%s)\b)' % '|'.join(HTML), '&lt;', body)

        body = re.sub(r'<table data-view="cards">.*?</table>', self.cards, body, flags=re.S)
        # Hints first: inside a step they are then indented with the rest of it.
        body = re.sub(r'{% hint style="(\w+)" %}\s*(.*?)\s*{% endhint %}',
                      lambda m: f':::{HINTS.get(m.group(1), "note")}\n{m.group(2)}\n:::', body, flags=re.S)
        while '{% stepper %}' in body:  # a stepper can hold another one: innermost first
            done = re.sub(r'{% stepper %}((?:(?!{% stepper %}).)*?){% endstepper %}', self.steps, body, flags=re.S)
            if done == body:
                break
            body = done
        body = re.sub(r'{% tabs %}(.*?){% endtabs %}', self.tabs, body, flags=re.S)
        body = re.sub(r'{% columns[^%]*%}', '<div class="q-columns">', body)
        body = re.sub(r'{% column .*?%}|{% column %}', '<div>\n', body)
        body = re.sub(r'{% endcolumn %}', '\n</div>', body)
        body = re.sub(r'{% endcolumns %}', '</div>', body)
        body = re.sub(r'{% (?:end)?(?:code|content-ref)[^%]*%}\n?', '', body)
        body = re.sub(r'{% file src="(.*?)" %}',
                      lambda m: f'[{os.path.basename(unquote(m.group(1)))}]({self.asset(m.group(1))})', body)
        body = re.sub(r'<i class="fa-[^"]*">:[^:]*:</i>\s*', '', body)

        def picture(m):
            self.imports.add('ThemedImage')
            return f'<ThemedImage light="{self.asset(m.group(2))}" dark="{self.asset(m.group(1))}" alt="{esc(m.group(3))}" />'
        body = re.sub(r'<figure><picture><source srcset="(.*?)"[^>]*><img src="(.*?)" alt="(.*?)"></picture>'
                      r'<figcaption></figcaption></figure>', picture, body)
        body = re.sub(r'<div align="left"><figure><img src="(.*?)" alt="(.*?)" width="48"><figcaption></figcaption></figure></div>',
                      lambda m: f'<img class="q-product-icon" src="{self.asset(m.group(1))}" alt="{esc(m.group(2))}" />', body)

        def button(m):
            self.imports.add('LinkButton')
            return f'<LinkButton href="{self.link(m.group(1))}" variant="{m.group(2)}">{m.group(3)}</LinkButton>'
        body = re.sub(r'<a href="([^"]*)" class="button (primary|secondary)">(.*?)</a>', button, body)

        # Addresses: Markdown links and images, then what is left in HTML.
        body = re.sub(r'(!?)\[([^\]]*)\]\(<([^>]+)>\)', lambda m: f'{m.group(1)}[{m.group(2)}]({m.group(3).replace(" ", "%20")})', body)

        def md(m):
            target = m.group(2)
            return f'{m.group(1)}({self.asset(target) if ".gitbook/assets/" in target else self.link(target)}{m.group(3) or ""})'
        body = re.sub(r'(\])\(([^)\s]+)(\s+"[^"]*")?\)', md, body)
        body = re.sub(r'(<a [^>]*?href=")([^"]+)(")', lambda m: m.group(1) + self.link(m.group(2)) + m.group(3), body)
        body = re.sub(r'((?:src|srcset)=")([^"]*\.gitbook/assets/[^"]+)(")', lambda m: m.group(1) + self.asset(m.group(2)) + m.group(3), body)

        # HTML as MDX wants it.
        body = re.sub(r'<(img|br|source)\b((?:[^>"]|"[^"]*")*?)\s*/?>', r'<\1\2 />', body)
        body = re.sub(r'</summary>\s*', '</summary>\n\n', body)
        body = re.sub(r'\s*</details>', '\n\n</details>', body)
        body = body.replace('@@OPEN@@', '{').replace('@@CLOSE@@', '}')
        body = self.restore(body)
        left = sorted(set(re.findall(r'{% *\w+', body)))
        if left:
            print(f'  not converted in {self.rel}: {", ".join(left)}')

        head = ['---', f'title: {json.dumps(long, ensure_ascii=False)}']
        if desc:
            head.append(f'description: {json.dumps(desc, ensure_ascii=False)}')
        if self.rel == 'README.md':
            # The home page: hero, search, what's new, get started, then the product
            # cards written in README.md. The blocks are components of site/src/components.
            headline, tagline, products = HERO[self.lang]
            head[1] = 'title: "QUANTI:"'
            head += ['template: splash', 'hero:', f'  title: {json.dumps(headline, ensure_ascii=False)}',
                     f'  tagline: {json.dumps(tagline, ensure_ascii=False)}']
            body = body.split('\n\n', 1)[1] if body.lstrip().startswith('QUANTI:') else body
            self.imports.update(HOME_BLOCKS)
            blocks = '\n\n'.join(f'<{name} lang="{self.lang}" />' for name in HOME_BLOCKS)
            body = f'{blocks}\n\n<h2 class="q-home-title q-home-block not-content">{products}</h2>\n\n{body}'
        else:
            head += ['sidebar:', f'  label: {json.dumps(short, ensure_ascii=False)}']
            if 'ThemedImage' in self.imports:
                head.append('tableOfContents: false')
        head.append('---')

        local = ({'QCard', 'QGrid', 'ThemedImage'} | set(HOME_BLOCKS)) & self.imports
        star = self.imports - local
        lines = []
        if star:
            lines.append(f"import {{ {', '.join(sorted(star))} }} from '@astrojs/starlight/components';")
        for name in sorted(local):
            lines.append(f"import {name} from '{os.path.relpath(os.path.join(SITE, 'src', 'components'), os.path.dirname(self.out()))}/{name}.astro';")
        return '\n'.join(head) + '\n\n' + '\n'.join(lines) + '\n\n' + body.strip() + '\n'

    def out(self):
        return os.path.join(DOCS, 'fr' if self.lang == 'fr' else '', address(self.rel), 'index.mdx')


def sidebar(pages, french):
    """The tree of SUMMARY.md as Starlight sidebar entries. A page with children becomes a group."""
    def entry(i):
        depth, rel, _, short = pages[i]
        children, j = [], i + 1
        while j < len(pages) and pages[j][0] > depth:
            if pages[j][0] == depth + 1:
                children.append(entry(j))
            j += 1
        if rel in MOVED:
            return {'label': short, 'translations': {'fr': "Cas d'usage"}, 'collapsed': True,
                    'items': json.load(open(os.path.join(SITE, 'src', 'use-cases-sidebar.json')))}
        if not children:
            return {'slug': address(rel)}
        group = {'label': short, 'collapsed': depth > 0, 'items': [{'slug': address(rel)}] + children}
        if rel in french:
            group['translations'] = {'fr': french[rel]}
        return group
    return [entry(i) for i, page in enumerate(pages) if page[0] == 0 and page[1] != 'README.md']


def description(path):
    """The description written at the top of a source page, if any."""
    if not os.path.exists(path):
        return ''
    m = re.match(r'---\n(.*?)\n---', open(path).read(), re.S)
    d = re.search(r'^description:\s*(?:>-?\s*\n)?((?:.+\n?)(?:^[ \t]+.+\n?)*)', m.group(1) + '\n', re.M) if m else None
    return ' '.join(d.group(1).split()).strip('"\'') if d else ''


def whats_new(pages, french_titles):
    """The pages added or edited last, read from the git history, for the home page.

    Returns {'en': [...], 'fr': [...]}. Empty when the history is not available
    (shallow clone): the home page then hides the block.
    """
    titles, tops, top = {}, {}, None
    for depth, rel, long, short in pages:
        top = (rel, short) if depth == 0 else top
        titles[rel], tops[rel] = long, top
    log = subprocess.run(['git', '-C', ROOT, 'log', '-M', '--no-merges', '--name-status', '--diff-filter=AM',
                          '--date=short', '--format=@@%ad', '-n', '500'], capture_output=True, text=True).stdout
    events = {}  # page -> [(day, 'A' or 'M')], latest first
    for commit in log.split('@@')[1:]:
        day, *lines = commit.strip().split('\n')
        files = [l.split('\t') for l in lines if '\t' in l]
        touched = [(kind, rel) for kind, rel in files if rel.endswith('.md')]
        if len(touched) > NEWS_BULK:
            continue
        for kind, rel in touched:
            # The landing page of a product already has its card on the home page.
            if rel in titles and tops[rel][0] != rel and rel not in MOVED and rel in URLS:
                events.setdefault(rel, []).append((date.fromisoformat(day), kind))
    latest = sorted(events, key=lambda rel: events[rel][0][0], reverse=True)[:NEWS_COUNT]
    out = {'en': [], 'fr': []}
    for rel in latest:
        last = events[rel][0][0]
        new = any(kind == 'A' and day >= last - timedelta(days=NEWS_FRESH) for day, kind in events[rel])
        top_rel, top_short = tops[rel]
        for lang, prefix, src in (('en', BASE, ROOT), ('fr', BASE + '/fr', os.path.join(ROOT, 'fr'))):
            french = lang == 'fr' and rel in french_titles
            out[lang].append({
                'href': f'{prefix}/{address(rel)}',
                'title': french_titles[rel][0] if french else titles[rel],
                'section': french_titles.get(top_rel, (0, top_short))[1] if lang == 'fr' else top_short,
                'description': description(os.path.join(src, rel)) or description(os.path.join(ROOT, rel)),
                'new': new,
                'date': last.isoformat(),
            })
    return out


def main():
    shutil.rmtree(DOCS, ignore_errors=True)
    shutil.rmtree(PUBLIC, ignore_errors=True)
    pages = summary(ROOT)
    french = {rel: short for _, rel, _, short in summary(os.path.join(ROOT, 'fr'))}
    french_titles = {rel: (long, short) for _, rel, long, short in summary(os.path.join(ROOT, 'fr'))}
    news = whats_new(pages, french_titles)
    json.dump(news, open(os.path.join(SITE, 'src', 'whats-new.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{len(news["en"])} pages in "What\'s new"')
    count = {'en': 0, 'fr': 0}
    for lang, src in (('en', ROOT), ('fr', os.path.join(ROOT, 'fr'))):
        titles = {rel: (long, short) for _, rel, long, short in summary(src)}
        for _, rel, long, short in pages:
            if rel in MOVED or not os.path.exists(os.path.join(src, rel)) or rel not in titles:
                continue  # generated elsewhere, or not translated yet
            page = Page(lang, rel)
            content = page.convert(*titles[rel])
            os.makedirs(os.path.dirname(page.out()), exist_ok=True)
            open(page.out(), 'w').write(content)
            count[lang] += 1
    print(f'{count["en"]} pages in English, {count["fr"]} in French')
    # The image of link previews: site/public is rebuilt at each run, the original lives in src/assets.
    for shared in ('og.png', 'favicon.png'):
        shutil.copy(os.path.join(SITE, 'src', 'assets', shared), os.path.join(SITE, 'public', shared))
    import_use_cases.main()
    json.dump(sidebar(pages, french), open(os.path.join(SITE, 'src', 'sidebar.json'), 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
