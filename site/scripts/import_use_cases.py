#!/usr/bin/env python3
"""Generate the Ask AI use case pages of the prototype.

    python3 site/scripts/import_use_cases.py

Two inputs, both in site/data/:
  use-cases.db.json    export of the published, global rows of qm_llm_use_cases
                       (no SQL template, no prompt): connectors, difficulty, output.
  use-cases.text.json  the title and text of each use case, in English and French,
                       its group and its address.

Writes one page per use case and one index per language under
src/content/docs/[fr/]ask-ai/use-cases/, and the sidebar entries in
src/use-cases-sidebar.json (read by astro.config.mjs).
"""
import json
import os
import shutil

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SITE)
DOCS = os.path.join(SITE, 'src', 'content', 'docs')
BASE = '/learn'
FOLDER = 'ask-ai/use-cases'
URLS = json.load(open(os.path.join(ROOT, 'reference', 'page-urls.json')))

# SKU of a connector -> (name, page of the documentation)
CONNECTORS = {
    'googleads': ('Google Ads', 'connectors/marketing-connectors/google-ads.md'),
    'meta': ('Meta Ads', 'connectors/marketing-connectors/meta-ads.md'),
    'googlesearchconsole': ('Google Search Console', 'connectors/marketing-connectors/googlesearchconsole-advertising.md'),
    'shopify-v2': ('Shopify', 'connectors/sales-analytics-connectors/shopify.md'),
    'bingads': ('Microsoft Advertising', 'connectors/marketing-connectors/microsoft-advertising.md'),
    'criteo': ('Criteo', 'connectors/marketing-connectors/criteo.md'),
    'snapchat': ('Snapchat', 'connectors/marketing-connectors/snapchat.md'),
    'tiktok': ('TikTok', 'connectors/marketing-connectors/tiktok-advertising.md'),
    'tag': ('QUANTI: tracking tags', 'tag-tracker/README.md'),
}
T = {
    'en': {
        'index_title': 'Use cases', 'index_desc': 'Ready-made analyses you run from your AI assistant connected to QUANTI:.',
        'index_intro': 'A **use case** is a ready-made analysis built on top of your [pre-built reports]({prebuilt}). '
                       'Where pre-built reports give you raw data tables, a use case combines and structures that data '
                       'to answer a specific business question, without requiring any SQL or data modeling knowledge.\n\n'
                       'You run a use case from your own AI assistant, once it is [connected to QUANTI:]({mcp}).',
        'need': 'What you need', 'connectors': 'Connectors', 'reports': 'Pre-built reports',
        'optional': 'Useful, not required', 'assistant': 'An AI assistant [connected to QUANTI:]({mcp}).',
        'get': 'What you get', 'dimensions': 'Dimensions', 'metrics': 'Metrics',
        'level': 'Level', 'levels': {'easy': 'Easy', 'medium': 'Medium', 'hard': 'Advanced'},
        'run': 'How to run it',
        'run_text': 'Ask your AI assistant, connected to QUANTI:, for this use case by its name.', 'sep': ': ',
        'setup': 'Connect your assistant', 'demo': 'Book a demo', 'all': 'All use cases',
    },
    'fr': {
        'index_title': "Cas d'usage", 'index_desc': "Des analyses prêtes à l'emploi, lancées depuis votre assistant IA connecté à QUANTI:.",
        'index_intro': "Un **cas d'usage** est une analyse prête à l'emploi, construite sur vos [rapports préconstruits]({prebuilt}). "
                       "Là où les rapports préconstruits vous donnent des tables de données brutes, un cas d'usage combine et "
                       "structure ces données pour répondre à une question business précise, sans connaissance de SQL ni de "
                       "modélisation de données.\n\n"
                       "Vous lancez un cas d'usage depuis votre propre assistant IA, une fois celui-ci [connecté à QUANTI:]({mcp}).",
        'need': 'Ce dont vous avez besoin', 'connectors': 'Connecteurs', 'reports': 'Rapports préconstruits',
        'optional': 'Utiles, non obligatoires', 'assistant': 'Un assistant IA [connecté à QUANTI:]({mcp}).',
        'get': 'Ce que vous obtenez', 'dimensions': 'Dimensions', 'metrics': 'Métriques',
        'level': 'Niveau', 'levels': {'easy': 'Facile', 'medium': 'Intermédiaire', 'hard': 'Avancé'},
        'run': 'Comment le lancer',
        'run_text': "Demandez ce cas d'usage par son nom à votre assistant IA, connecté à QUANTI:.", 'sep': ' : ',
        'setup': 'Connecter votre assistant', 'demo': 'Demander une démo', 'all': "Tous les cas d'usage",
    },
}
BUTTONS = "import { LinkButton } from '@astrojs/starlight/components';"


def local(rel, lang):
    """Address of a documentation page inside the site."""
    return BASE + ('/fr' if lang == 'fr' else '') + URLS[rel][len('https://docs.quanti.io'):]


def q(text):
    return json.dumps(text, ensure_ascii=False)


def page(case, row, lang):
    t, text = T[lang], case[lang]
    mcp = local('mcp-server/mcp-set-up.md', lang)
    skus = case.get('skus', row.get('required_skus') or [])
    out = ['---', f'title: {q(text["title"])}', f'description: {q(text["text"].split(chr(10))[0])}', '---', '',
           BUTTONS, '', text['text'], '', f'## {t["need"]}', '']
    links = [f'[{CONNECTORS[s][0]}]({local(CONNECTORS[s][1], lang)})' for s in skus if s in CONNECTORS]
    if links:
        out.append(f'* **{t["connectors"]}**{t["sep"]}{", ".join(links)}')
    if case.get('reports'):
        out.append(f'* **{t["reports"]}**{t["sep"]}' + ', '.join(f'`{r}`' for r in case['reports']))
    if case.get('optionalReports'):
        out.append(f'* **{t["optional"]}**{t["sep"]}' + ', '.join(f'`{r}`' for r in case['optionalReports']))
    out.append('* ' + t['assistant'].format(mcp=mcp))
    level = (row.get('difficulty') or '').lower()
    if level in t['levels']:
        out.append(f'* **{t["level"]}**{t["sep"]}{t["levels"][level]}')
    output = row.get('output') or {}
    if output:
        out += ['', f'## {t["get"]}', '']
        for key, label in (('Dimensions', t['dimensions']), ('Metrics', t['metrics'])):
            names = ', '.join(f'`{c["Alias"]}`' for c in output.get(key) or [])
            if names:
                out.append(f'* **{label}**{t["sep"]}{names}')
    out += ['', f'## {t["run"]}', '', t['run_text'], '',
            f'<LinkButton href="{mcp}" variant="primary">{t["setup"]}</LinkButton>',
            f'<LinkButton href="https://www.quanti.io/contact" variant="secondary">{t["demo"]}</LinkButton>', '']
    return '\n'.join(out)


def index(data, lang):
    t = T[lang]
    prefix = BASE + ('/fr' if lang == 'fr' else '')
    intro = t['index_intro'].format(prebuilt=local('concepts/pre-built-report.md', lang), mcp=local('mcp-server/mcp-set-up.md', lang))
    out = ['---', f'title: {q(t["index_title"])}', f'description: {q(t["index_desc"])}',
           'sidebar:', f'  label: {q(t["all"])}', '---', '', BUTTONS, '', intro, '']
    for group in data['groups']:
        out += [f'## {group[lang]}', '']
        for case in data['cases']:
            if case['group'] == group['id']:
                first = case[lang]['text'].split('\n')[0]
                out.append(f'* [{case[lang]["title"]}]({prefix}/{FOLDER}/{case["path"]}){t["sep"]}{first}')
        out.append('')
    out += [f'<LinkButton href="https://www.quanti.io/contact" variant="primary">{t["demo"]}</LinkButton>', '']
    return '\n'.join(out)


def main():
    data = json.load(open(os.path.join(SITE, 'data', 'use-cases.text.json')))
    rows = {r['slug']: r for r in json.load(open(os.path.join(SITE, 'data', 'use-cases.db.json')))}
    missing = set(rows) - {c['db'] for c in data['cases']}
    if missing:
        raise SystemExit(f'No text for: {", ".join(sorted(missing))}')
    for lang in ('en', 'fr'):
        folder = os.path.join(DOCS, 'fr' if lang == 'fr' else '', FOLDER)
        shutil.rmtree(folder, ignore_errors=True)
        os.makedirs(folder)
        open(os.path.join(folder, 'index.mdx'), 'w').write(index(data, lang))
        for case in data['cases']:
            open(os.path.join(folder, case['path'] + '.mdx'), 'w').write(page(case, rows[case['db']], lang))
    sidebar = [{'slug': FOLDER}]
    for group in data['groups']:
        sidebar.append({'label': group['en'], 'translations': {'fr': group['fr']}, 'collapsed': True,
                        'items': [{'slug': f'{FOLDER}/{c["path"]}'} for c in data['cases'] if c['group'] == group['id']]})
    json.dump(sidebar, open(os.path.join(SITE, 'src', 'use-cases-sidebar.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{len(data["cases"])} use cases, 2 languages')


if __name__ == '__main__':
    main()
