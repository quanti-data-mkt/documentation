#!/usr/bin/env python3
"""Write the "Pre-built reports" section of every connector page from the
connector definitions, in English and in French.

The pre-built reports of a connector are defined in the connectors repository
(<connector>/prebuilds/*.json): name, purpose, table, and every column with its
type and description. Those files are the source of truth; this script copies
what readers need into reference/prebuilds.json, then writes from it, for each
connector page, one section per report:

    ### Campaign Stats
    What the report holds and what it is for.
    Table: `campaign_stats`
    <details><summary>Columns</summary> Dimensions and metrics tables </details>

    python3 scripts/build_report_sections.py --refresh <connectors repo>  # 1. copy the definitions
    python3 scripts/build_report_sections.py                              # 2. rewrite the pages
    python3 scripts/build_report_sections.py --check                      # exit 1 if a page is out of date

--refresh reads the definitions at origin/main of the connectors repository
(git show: the working copy is never read nor changed). Run `git fetch` there first.

French: the texts come from reference/prebuilds.fr.json (English text → French
text). A text missing there is written in English and listed by the script.

Pages left alone: those not in reference/connectors.json, connectors without
pre-built reports, and pages whose reports are written by hand in this format
already (Pipedrive): they hold more than the definitions (groups, joins).
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, 'reference', 'connectors.json')
DEFINITIONS = os.path.join(ROOT, 'reference', 'prebuilds.json')
FRENCH = os.path.join(ROOT, 'reference', 'prebuilds.fr.json')

START = '<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->'
END = '<!-- End of the pre-built reports -->'
# Headings under which pages listed their reports before this script.
OLD = re.compile(r'^## *(?:<mark[^>]*>)?\s*(?:Pre-?built (?:reports?|tables|queries)|Available reports|Data schema|'
                 r'Rapports disponibles|Schéma des données|Requêtes pre-built)\b.*$', re.I | re.M)
# Where the section goes in a page that has none.
BEFORE = re.compile(r'^## *(?:<mark[^>]*>)?\s*(?:Custom (?:reports?|quer(?:y|ies))|Rapports? personnalisés?|'
                    r'Requêtes? personnalisées?|Scheduling|Planification|Notes|Troubleshooting|Dépannage)\b', re.I | re.M)

TEXT = {
    'en': {'title': 'Pre-built reports', 'columns': 'Columns', 'dims': 'Dimensions', 'metrics': 'Metrics',
           'col': 'Column', 'type': 'Type', 'desc': 'Description', 'key': 'key', 'table': 'Table',
           'dimension_tables': 'Dimension tables', 'fact_tables': 'Fact tables',
           'intro': lambda n: (f'This connector comes with {n} pre-built reports. Each report is a table in your data warehouse, '
                               'with the columns listed below.' if n > 1 else
                               'This connector comes with one pre-built report: a table in your data warehouse, '
                               'with the columns listed below.'),
           'keys': 'Columns marked (key) identify a row.'},
    'fr': {'title': 'Pre-built reports', 'columns': 'Colonnes', 'dims': 'Dimensions', 'metrics': 'Métriques',
           'col': 'Colonne', 'type': 'Type', 'desc': 'Description', 'key': 'clé', 'table': 'Table',
           'dimension_tables': 'Tables de dimensions', 'fact_tables': 'Tables de faits',
           'intro': lambda n: (f'Ce connecteur propose {n} pre-built reports. Chaque rapport est une table de votre data '
                               'warehouse, avec les colonnes listées ci-dessous.' if n > 1 else
                               'Ce connecteur propose un pre-built report : une table de votre data warehouse, '
                               'avec les colonnes listées ci-dessous.'),
           'keys': 'Les colonnes marquées (clé) identifient une ligne.'},
}


# #region refresh
def refresh(repo, ref='origin/main'):
    """Copy, from the connectors repository, what the pages need of each pre-built report."""
    def git(*args):
        return subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, check=True).stdout

    files = [f for f in git('ls-tree', '-r', '--name-only', ref).split('\n')
             if re.match(r'[^/]+/prebuilds/[^/]+\.json$', f)]
    out = {}
    for path in sorted(files):
        data = json.loads(git('show', f'{ref}:{path}'))
        if 'connectorsaccountpush' in data:
            continue  # a reverse connector: it sends data, it has no report
        report = data.get('connectorsaccountrequest', data)
        schema = report.get('schema') or {}
        if not schema.get('tableName'):
            continue
        columns = []

        def add(fields, prefix=''):
            for field in fields if isinstance(fields, list) else []:
                if not isinstance(field, dict):
                    continue
                meta = field.get('databaseMetaData') or {}
                name = meta.get('name') or field.get('fieldId')
                if not name:
                    continue
                columns.append({'name': prefix + name, 'type': meta.get('type') or '',
                                'description': ' '.join((meta.get('description') or '').split()),
                                'metric': bool(meta.get('isMetric')), 'key': bool(meta.get('quantiId'))})
                add(field.get('children'), prefix + name + '.')
        add(schema.get('orderedFields'))
        out.setdefault(path.split('/')[0], []).append({
            'id': report.get('id') or os.path.basename(path)[:-5],
            'name': report.get('name') or report.get('id'),
            'description': ' '.join((report.get('description') or '').split()),
            'purpose': ' '.join((report.get('purpose') or data.get('purpose') or '').split()),
            'table': schema['tableName'],
            'dimension': bool(report.get('isDimension')),
            'columns': columns,
        })
    head = git('rev-parse', '--short', ref).strip()
    json.dump({'_source': f'connectors repository, {ref} at {head}', 'connectors': out},
              open(DEFINITIONS, 'w'), ensure_ascii=False, indent=1)
    print(f'reference/prebuilds.json: {sum(len(v) for v in out.values())} reports of {len(out)} connectors ({head}).')
# #endregion


# #region section
def sentence(text):
    """A text that ends like a sentence, so that two of them can follow each other."""
    text = text.strip()
    return text if not text or text[-1] in '.!?:' else text + '.'


def cell(text):
    return text.replace('|', '\\|').replace('\n', ' ')


def section(reports, lang, tr, missing, hints):
    """The section of a page, from its reports."""
    t = TEXT[lang]

    def say(text):
        if lang == 'en' or not text:
            return text
        if text not in tr:
            missing.add(text)
            return text
        return tr[text]

    lines = [START, f'## {t["title"]}', '', t['intro'](len(reports)) + ' ' + t['keys'], '']
    for hint in hints:
        lines += [hint, '']
    groups = [(t['dimension_tables'], [r for r in reports if r['dimension']]),
              (t['fact_tables'], [r for r in reports if not r['dimension']])]
    groups = [(title, items) for title, items in groups if items]
    for title, items in groups:
        if len(groups) > 1:
            lines += [f'## {title}', '']
        for report in sorted(items, key=lambda r: r['name'].lower()):
            lines += [f'### {report["name"]}', '']
            about = ' '.join(sentence(x) for x in (say(report['description']), say(report['purpose'])) if x)
            if about:
                lines += [about, '']
            lines += [f'{t["table"]}: `{report["table"]}`', '', '<details>', f'<summary>{t["columns"]}</summary>', '']
            for label, cols in ((t['dims'], [c for c in report['columns'] if not c['metric']]),
                                (t['metrics'], [c for c in report['columns'] if c['metric']])):
                if not cols:
                    continue
                lines += [f'#### {label}', '', f'| {t["col"]} | {t["type"]} | {t["desc"]} |', '|---|---|---|']
                for c in cols:
                    key = f' ({t["key"]})' if c['key'] else ''
                    lines.append(f'| `{c["name"]}`{key} | {c["type"]} | {cell(say(c["description"]))} |')
                lines.append('')
            lines += ['</details>', '']
    lines += [END]
    return '\n'.join(lines)
# #endregion


# #region rewrite
def rewrite(text, new):
    """The page with its reports section replaced by `new` (or added)."""
    if START in text:
        before, rest = text.split(START, 1)
        after = rest.split(END, 1)[1] if END in rest else ''
        return before + new + after, []
    old = OLD.search(text)
    if old:
        nxt = re.search(r'^## ', text[old.end():], re.M)
        end = old.end() + nxt.start() if nxt else len(text)
        body = text[old.start():end]
        # Hints of the old section say something the definitions do not: they are kept.
        hints = re.findall(r'{% hint [^%]*%}.*?{% endhint %}', body, re.S)
        # So do the help fragments of the product ("### key — Title"), read by its help panel:
        # they move after the section.
        fragments = re.findall(r'^### [^\n]* — .*?(?=^#{1,3} |\Z)', body, re.S | re.M)
        fragments = [f.strip() for f in fragments if not re.match(r'### .* — `[^`]+`\s*$', f.split('\n')[0])]
        if fragments:
            new = new + '\n\n' + '\n\n'.join(fragments)
        tail = text[end:]
        sep = '' if text[:old.start()].endswith('\n\n') else '\n'
        return text[:old.start()] + sep + new + '\n\n' + tail.lstrip('\n') if tail else text[:old.start()] + sep + new + '\n', hints
    at = BEFORE.search(text)
    if at:
        return text[:at.start()] + new + '\n\n' + text[at.start():], []
    return text.rstrip('\n') + '\n\n' + new + '\n', []


def hints_of(text):
    """Hints kept from the old section, once the page is generated: those before the first group or report."""
    if START not in text:
        return None
    part = text.split(START, 1)[1].split(END, 1)[0]
    hint = re.compile(r'{% hint [^%]*%}.*?{% endhint %}', re.S)
    # A hint may hold a heading of its own: look for the first heading outside the hints.
    blank = hint.sub(lambda m: re.sub(r'[^\n]', ' ', m.group(0)), part)
    titles = '|'.join(re.escape(TEXT[lang]['title']) for lang in TEXT)
    first = re.search(r'^#{2,3} (?!(?:%s)\s*$)' % titles, blank, re.M)
    stop = first.start() if first else len(part)
    return [m.group(0) for m in hint.finditer(part) if m.start() < stop]


# #endregion


# #region main
def main():
    if '--refresh' in sys.argv:
        refresh(sys.argv[sys.argv.index('--refresh') + 1])
        return
    check = '--check' in sys.argv
    defs = json.load(open(DEFINITIONS))['connectors']
    tr = json.load(open(FRENCH)) if os.path.exists(FRENCH) else {}
    catalog = json.load(open(CATALOG))['connectors']
    missing, changed, skipped = set(), [], []
    for entry in catalog:
        reports = defs.get(entry.get('sku') or '')
        if not reports:
            continue
        for lang, base in (('en', ''), ('fr', 'fr')):
            path = os.path.join(ROOT, base, entry['page'])
            if not os.path.exists(path):
                continue
            text = open(path).read()
            if START not in text and re.search(r'^Tables? ?: `', text, re.M):
                skipped.append(os.path.relpath(path, ROOT))
                continue
            kept = hints_of(text)
            if kept is None:
                _, kept = rewrite(text, '')
            new, _ = rewrite(text, section(reports, lang, tr, missing, kept))
            new = re.sub(r'\(#(?:prebuilt-reports|pre-built-tables|available-reports)\)', '(#pre-built-reports)', new)
            if new != text:
                changed.append(os.path.relpath(path, ROOT))
                if not check:
                    open(path, 'w').write(new)
    if skipped:
        print('written by hand, left alone: ' + ', '.join(sorted(set(skipped))))
    if missing:
        print(f'{len(missing)} text(s) without a French translation in reference/prebuilds.fr.json (written in English).')
        if '--missing' in sys.argv:
            json.dump(sorted(missing), open(sys.argv[sys.argv.index('--missing') + 1], 'w'), ensure_ascii=False, indent=1)
    if check:
        if changed:
            print('Out of date, run scripts/build_report_sections.py: ' + ', '.join(changed))
            sys.exit(1)
        print('Report sections are up to date.')
    else:
        print(f'{len(changed)} page(s) rewritten.')


if __name__ == '__main__':
    main()
# #endregion
