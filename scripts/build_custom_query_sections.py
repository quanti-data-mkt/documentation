#!/usr/bin/env python3
"""Write the JSON format of custom queries in every connector page, from the connector
definitions, in English and in French.

A connector that accepts custom queries declares their JSON in its conf.json
(customRequests.requestSchema, in the connectors repository). That schema is the source
of truth: this script copies it into reference/custom-requests.json, with the requests of
the connector's pre-built reports, then writes for each connector page a block:

    ### JSON format          the keys, required or not, type, allowed values
    ### Examples             up to two pre-built report requests, valid against the schema
    ### Values known to work the values those pre-built reports use, per key

The block goes under the page's "Custom query" heading, before its first sub-heading:
what is written by hand around it (provider pitfalls, attribution windows…) is kept.
A page without that heading gets one, after its pre-built reports.

    python3 scripts/build_custom_query_sections.py --refresh <connectors repo>  # 1. copy the definitions
    python3 scripts/build_custom_query_sections.py [--only <sku>]               # 2. rewrite the pages
    python3 scripts/build_custom_query_sections.py --check                      # exit 1 if a page is out of date

--refresh reads origin/main of the connectors repository (git show: the working copy is
never read nor changed). Run `git fetch` there first.

French: texts come from reference/custom-requests.fr.json, then reference/prebuilds.fr.json
(English text → French text). A text missing in both is written in English and listed.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, 'reference', 'connectors.json')
DEFINITIONS = os.path.join(ROOT, 'reference', 'custom-requests.json')
FRENCH = [os.path.join(ROOT, 'reference', name) for name in ('custom-requests.fr.json', 'prebuilds.fr.json')]

START = '<!-- Custom query format: written by scripts/build_custom_query_sections.py from the connector definitions. Edit the connector, then run the script. -->'
END = '<!-- End of the custom query format -->'
HEADING = re.compile(r'^## *(?:<mark[^>]*>)?\s*(?:Custom (?:reports?|quer(?:y|ies))|Rapports? personnalisés?|'
                     r'Requêtes? personnalisées?)\b.*$', re.I | re.M)
PREBUILDS_END = '<!-- End of the pre-built reports -->'
MAX_EXAMPLES = 2

TEXT = {
    'en': {'heading': 'Custom query', 'format': 'JSON format', 'examples': 'Examples', 'known': 'Values known to work',
           'intro': 'A custom query is one JSON object, with the keys below.',
           'strict': 'Any other key is removed when the query is saved.',
           'key': 'Key', 'req': 'Required', 'type': 'Type', 'values': 'Values', 'desc': 'Description',
           'yes': 'Yes', 'no': 'No', 'default': 'default:',
           'ex_intro': 'Requests of QUANTI: pre-built reports, which run in production.',
           'ex_of': 'pre-built report',
           'known_intro': 'Values used by the pre-built reports of this connector. Other values may exist in the provider\'s API: '
                          'check its documentation before using one.'},
    'fr': {'heading': 'Custom query', 'format': 'Format JSON', 'examples': 'Exemples', 'known': 'Valeurs qui fonctionnent',
           'intro': 'Une custom query est un objet JSON, avec les clés ci-dessous.',
           'strict': 'Toute autre clé est retirée à l\'enregistrement de la requête.',
           'key': 'Clé', 'req': 'Obligatoire', 'type': 'Type', 'values': 'Valeurs', 'desc': 'Description',
           'yes': 'Oui', 'no': 'Non', 'default': 'par défaut :',
           'ex_intro': 'Requêtes de pre-built reports QUANTI:, qui tournent en production.',
           'ex_of': 'pre-built report',
           'known_intro': 'Valeurs utilisées par les pre-built reports de ce connecteur. D\'autres valeurs peuvent exister dans '
                          'l\'API du fournisseur : vérifiez sa documentation avant d\'en utiliser une.'},
}


# #region refresh
def valid(request, schema):
    """Whether a pre-built report request is also a valid custom query: same keys, allowed values."""
    props = schema.get('properties') or {}
    if not isinstance(request, dict) or any(k not in request for k in schema.get('required') or []):
        return False
    for key, value in request.items():
        if value is None:
            continue
        spec = props.get(key)
        if spec is None:
            return False
        values = value if isinstance(value, list) else [value]
        allowed = spec.get('enum') or (spec.get('items') or {}).get('enum')
        if allowed and any(v not in allowed for v in values):
            return False
        if spec.get('type') == 'array' and not isinstance(value, list):
            return False
    return True


def refresh(repo, ref='origin/main'):
    """Copy, from the connectors repository, the custom query schema of each connector and its usable examples."""
    def git(*args):
        return subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, check=True).stdout

    files = git('ls-tree', '-r', '--name-only', ref).split('\n')
    out = {}
    for path in sorted(f for f in files if re.match(r'[^/]+/conf\.json$', f)):
        conf = json.loads(git('show', f'{ref}:{path}'))
        custom = conf.get('customRequests') or {}
        schema = custom.get('requestSchema')
        if not custom.get('enabled') or not isinstance(schema, dict) or not schema.get('properties'):
            continue
        sku = path.split('/')[0]
        examples = []
        for pb in sorted(f for f in files if f.startswith(f'{sku}/prebuilds/') and f.endswith('.json')):
            data = json.loads(git('show', f'{ref}:{pb}'))
            report = data.get('connectorsaccountrequest') or {}
            request = data.get('request')
            if report.get('isDimension') or not valid(request, schema):
                continue
            examples.append({'id': report.get('id') or os.path.basename(pb)[:-5],
                             'name': report.get('name') or report.get('id'),
                             'request': {k: v for k, v in request.items() if v is not None}})
        out[sku] = {'schema': schema, 'strict': bool(custom.get('strictRequestSchema')), 'examples': examples}
    head = git('rev-parse', '--short', ref).strip()
    json.dump({'_source': f'connectors repository, {ref} at {head}', 'connectors': out},
              open(DEFINITIONS, 'w'), ensure_ascii=False, indent=1)
    print(f'reference/custom-requests.json: {len(out)} connectors ({head}).')
# #endregion


# #region section
def cell(text):
    return text.replace('|', '\\|').replace('\n', ' ')


def compact(request):
    """One key per line, each value on its line: short enough to read, still valid JSON."""
    rows = [f'  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}' for k, v in request.items()]
    return '{\n' + ',\n'.join(rows) + '\n}'


def pick(examples):
    """Up to MAX_EXAMPLES examples: the shortest without breakdowns, then the shortest with."""
    def size(e):
        return len(json.dumps(e['request']))
    plain = sorted((e for e in examples if not e['request'].get('breakdowns')), key=size)
    split = sorted((e for e in examples if e['request'].get('breakdowns')), key=size)
    chosen = plain[:1] + split[:1]
    rest = sorted((e for e in examples if e not in chosen), key=size)
    return (chosen + rest)[:MAX_EXAMPLES]


def section(defn, lang, tr, missing):
    """The generated block of a page, from its connector definition."""
    t = TEXT[lang]

    def say(text):
        if lang == 'en' or not text:
            return text
        if text not in tr:
            missing.add(text)
            return text
        return tr[text]

    schema = defn['schema']
    props = schema['properties']
    required = set(schema.get('required') or [])
    lines = [START, f'### {t["format"]}', '', t['intro'] + (' ' + t['strict'] if defn['strict'] else ''), '',
             f'| {t["key"]} | {t["req"]} | {t["type"]} | {t["values"]} | {t["desc"]} |', '|---|---|---|---|---|']
    for key, spec in props.items():
        kind = spec.get('type') or ''
        if kind == 'array':
            kind = f'array of {(spec.get("items") or {}).get("type") or "any"}'
        allowed = spec.get('enum') or (spec.get('items') or {}).get('enum') or []
        values = ', '.join(f'`{v}`' for v in allowed)
        if 'default' in spec:
            values = (values + ' · ' if values else '') + f'{t["default"]} `{json.dumps(spec["default"])}`'
        lines.append(f'| `{key}` | {t["yes"] if key in required else t["no"]} | {kind} | {values} | '
                     f'{cell(say(" ".join((spec.get("description") or "").split())))} |')
    lines.append('')

    examples = pick(defn['examples'])
    if examples:
        lines += [f'### {t["examples"]}', '', t['ex_intro'], '']
        for e in examples:
            # Report names stay in English in French pages, as in their pre-built reports section.
            lines += [f'**{e["name"]}** ({t["ex_of"]} `{e["id"]}`)', '', '```json', compact(e['request']), '```', '']
        known = []
        for key, spec in props.items():
            if spec.get('enum') or (spec.get('items') or {}).get('enum'):
                continue
            seen = []
            for e in defn['examples']:
                value = e['request'].get(key)
                for v in value if isinstance(value, list) else [value]:
                    if isinstance(v, str) and v and v not in seen:
                        seen.append(v)
            if seen:
                known.append(f'- `{key}`: ' + ', '.join(f'`{v}`' for v in sorted(seen)))
        if known:
            lines += [f'### {t["known"]}', '', t['known_intro'], ''] + known + ['']
    lines.append(END)
    return '\n'.join(lines)
# #endregion


# #region rewrite
def rewrite(text, block, lang):
    """The page with its generated block replaced, or placed under its Custom query heading."""
    if START in text:
        before, rest = text.split(START, 1)
        after = rest.split(END, 1)[1] if END in rest else ''
        return before + block + after
    at = HEADING.search(text)
    if at:
        nxt = re.search(r'^## ', text[at.end():], re.M)
        end = at.end() + nxt.start() if nxt else len(text)
        sub = re.search(r'^### ', text[at.end():end], re.M)
        pos = at.end() + sub.start() if sub else end
        return text[:pos].rstrip('\n') + '\n\n' + block + '\n\n' + text[pos:].lstrip('\n')
    new = f'## {TEXT[lang]["heading"]}\n\n{block}'
    if PREBUILDS_END in text:
        pos = text.index(PREBUILDS_END) + len(PREBUILDS_END)
        return text[:pos] + '\n\n' + new + '\n\n' + text[pos:].lstrip('\n')
    return text.rstrip('\n') + '\n\n' + new + '\n'
# #endregion


# #region main
def main():
    if '--refresh' in sys.argv:
        refresh(sys.argv[sys.argv.index('--refresh') + 1])
        return
    check = '--check' in sys.argv
    only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None
    defs = json.load(open(DEFINITIONS))['connectors']
    tr = {}
    for path in reversed(FRENCH):
        if os.path.exists(path):
            tr.update(json.load(open(path)))
    catalog = json.load(open(CATALOG))['connectors']
    missing, changed = set(), []
    for entry in catalog:
        sku = entry.get('sku') or ''
        if sku not in defs or (only and sku != only):
            continue
        for lang, base in (('en', ''), ('fr', 'fr')):
            path = os.path.join(ROOT, base, entry['page'])
            if not os.path.exists(path):
                continue
            text = open(path).read()
            new = rewrite(text, section(defs[sku], lang, tr, missing), lang)
            if new != text:
                changed.append(os.path.relpath(path, ROOT))
                if not check:
                    open(path, 'w').write(new)
    if missing:
        print(f'{len(missing)} text(s) without a French translation (written in English): '
              + '; '.join(sorted(missing)))
    if check:
        if changed:
            print('Out of date, run scripts/build_custom_query_sections.py: ' + ', '.join(changed))
            sys.exit(1)
        print('Custom query sections are up to date.')
    else:
        print(f'{len(changed)} page(s) rewritten.')


if __name__ == '__main__':
    main()
# #endregion
