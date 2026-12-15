#!/usr/bin/env python3
"""Generate the visuals of the product pages: overview diagrams and card covers.

    python3 scripts/gen_product_visuals.py

Writes SVG files into .gitbook/assets/ (English) and fr/.gitbook/assets/ (French).
Every text is looked up in FR below; a text missing from FR stays in English. Each product has its own colour, taken
from its icon (product-<name>.svg). Three families of visuals:

  * <product>-overview.svg / _dark.svg   the diagram at the top of the page
  * usecase_*.svg, guide_*.svg           dark covers: what you can do
  * feature_*.svg                        light covers: features to go further

To add a cover, add a line to COVERS and run the script again.
"""
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = {'en': os.path.join(ROOT, '.gitbook', 'assets'),
       'fr': os.path.join(ROOT, 'fr', '.gitbook', 'assets')}
LANG = 'en'

SANS = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Fira Code', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

BASE = {50: '#f9fafb', 100: '#f3f4f6', 200: '#e5e7eb', 300: '#d1d5db', 400: '#9ca3af',
        500: '#6b7280', 600: '#4b5563', 700: '#374151', 800: '#1f2937', 900: '#111827',
        950: '#030712'}
WHITE = '#ffffff'

# shades: strongest to lightest, as in the product icon.
# on: text colour on the strongest shade. line: flow colour on a light / dark background.
PRODUCTS = {
    'track': {'shades': ['#103ffa', '#3470ff', '#88bdff', '#d6ebff'], 'on': WHITE,
              'line': ('#103ffa', '#88bdff')},
    'connect': {'shades': ['#ff340f', '#ff5e37', '#ff9570', '#ffc1a8'], 'on': WHITE,
                'line': ('#ff340f', '#ff9570')},
    'store': {'shades': ['#10ff9c', '#6fffc6', '#aeffde', '#d5ffee'], 'on': BASE[950],
              'line': ('#00c26d', '#10ff9c')},
    'activate': {'shades': ['#ff12bf', '#ff58df', '#ffc6f7', '#ffe3fb'], 'on': WHITE,
                 'line': ('#ff12bf', '#ff58df')},
    'ask-ai': {'shades': ['#f7e20e', '#fcf14d', '#fdf98e', '#fefdc4'], 'on': BASE[950],
               'line': (BASE[950], '#f7e20e')},
}


FR = {
    # cover eyebrows and footers
    'USE CASE': "CAS D'USAGE", 'USE CASES': "CAS D'USAGE", 'FEATURE': 'FONCTIONNALITÉ',
    'STEP BY STEP': 'PAS À PAS', 'SERVER-SIDE TAGGING': 'TAGGING SERVER-SIDE', 'AD URLS': 'URL DES ANNONCES',
    'YOUR TABLES': 'VOS TABLES', 'DATES AND KEYS': 'DATES ET CLÉS', 'REVERSE CONNECTORS': 'CONNECTEURS REVERSE',
    'META CONVERSIONS API': 'API CONVERSIONS META', 'MCP SERVER': 'SERVEUR MCP', 'DASHBOARDS': 'TABLEAUX DE BORD',
    # cover titles
    'Bid on': 'Enchérir sur', 'profit margin': 'la marge', 'All Track': 'Tous les cas', 'use cases': "d'usage Track",
    'Shopify events': 'Shopify', 'in real time': 'en temps réel', 'Any tool,': 'Tout outil,',
    'by webhook': 'par webhook', 'Weather and': 'Météo et', 'calendar data': 'calendrier',
    'Insertion': 'Stratégies', 'strategies': "d'insertion", 'Data': 'Concepts', 'concepts': 'de données',
    'Security': 'Sécurité', 'and costs': 'et coûts', 'Configure': 'Configurer',
    'Offline': 'Conversions', 'conversions': 'hors ligne', 'Customer': 'Audiences', 'audiences': 'clients',
    'Server-side': 'Événements', 'events': 'server-side', 'Sync': 'Heure', 'schedule': 'de sync',
    'Ask your data': 'Interrogez', 'in plain words': 'vos données', 'Dashboards': 'Tableaux de bord',
    'from a prompt': 'sur un prompt', 'Reusable': 'Analyses', 'analyses': 'réutilisables',
    # diagram eyebrows
    'YOUR SITE': 'VOTRE SITE', 'WHERE IT GOES': 'DESTINATIONS', 'YOUR TOOLS': 'VOS OUTILS',
    'WHERE IT LANDS': 'DESTINATION', 'WHAT COMES IN': 'CE QUI ENTRE', 'WHAT READS IT': 'CE QUI LE LIT',
    'YOUR DATA': 'VOS DONNÉES', 'YOUR ASSISTANT': 'VOTRE ASSISTANT',
    # diagram nodes
    'Your site or app': 'Votre site ou app', 'web and app events': 'événements web et app',
    'Server-side tagging': 'Tagging server-side', 'your Tag Manager server container': 'votre conteneur serveur Tag Manager',
    'tag.yoursite.com': 'tag.votresite.com', 'Tracking tags': 'Tags de suivi',
    'a JavaScript tag on your pages': 'un tag JavaScript sur vos pages',
    'and your other destinations': 'et vos autres destinations', 'Your data warehouse': 'Votre data warehouse',
    'Your platforms': 'Vos plateformes', 'ads, analytics, sales, files': 'pub, analytics, ventes, fichiers',
    'Any other tool': 'Tout autre outil', 'events as they happen': 'les événements en direct',
    'Connectors': 'Connecteurs', 'syncs on a schedule': 'synchronisations planifiées',
    'Real-time webhooks': 'Webhooks temps réel', 'a dedicated HTTPS endpoint': "un point d'entrée HTTPS dédié",
    'ready-to-use tables': "des tables prêtes à l'emploi", 'your platforms and tools': 'vos plateformes et outils',
    'your sites and apps': 'vos sites et apps', 'BigQuery, Snowflake or ClickHouse': 'BigQuery, Snowflake ou ClickHouse',
    'managed or your own': 'managé ou le vôtre', 'back to your platforms': 'retour vers vos plateformes',
    'your own AI assistant': 'votre propre assistant IA', 'a table or a view': 'une table ou une vue',
    'Reverse connectors': 'Connecteurs reverse', 'on a schedule or on demand': 'planifié ou à la demande',
    'source, mapping, sync mode': 'source, mapping, mode de sync', 'conversions and audiences': 'conversions et audiences',
    'events and audiences': 'événements et audiences', 'GA4 and Adobe': 'GA4 et Adobe',
    'events and offline data': 'événements et données offline', 'Your AI assistant': 'Votre assistant IA',
    'QUANTI: MCP server': 'Serveur MCP QUANTI:', 'read-only queries, OAuth 2.0': 'lecture seule, OAuth 2.0',
    'queried directly': 'interrogé directement', 'live, shareable pages': 'pages live, partageables',
    # diagram descriptions (alt text)
    'Your site sends events to your own tagging server, which forwards them to GA4 and your other destinations. Tracking tags write events straight into your data warehouse. Enrichment lets your tags read your data warehouse.':
        'Votre site envoie ses événements à votre propre serveur de tagging, qui les transmet à GA4 et à vos autres destinations. Les tags de suivi écrivent les événements directement dans votre data warehouse. Enrichment permet à vos tags de lire votre data warehouse.',
    'Connectors sync the data of your platforms into your data warehouse on a schedule. Real-time webhooks receive events from any other tool on a dedicated HTTPS endpoint and write them into your data warehouse.':
        "Les connecteurs synchronisent les données de vos plateformes dans votre data warehouse selon un planning. Les webhooks temps réel reçoivent les événements de tout autre outil sur un point d'entrée HTTPS dédié et les écrivent dans votre data warehouse.",
    'Connect and Track write into your data warehouse, which QUANTI: runs for you or which is your own BigQuery, Snowflake or ClickHouse. Activate and Ask AI read it.':
        'Connect et Track écrivent dans votre data warehouse, que QUANTI: gère pour vous ou qui est votre propre BigQuery, Snowflake ou ClickHouse. Activate et Ask AI le lisent.',
    'A reverse connector reads a table or a view of your data warehouse and sends it to Google Ads, Meta, Google Analytics 4 or Adobe Analytics, on a schedule or on demand.':
        'Un connecteur reverse lit une table ou une vue de votre data warehouse et l’envoie à Google Ads, Meta, Google Analytics 4 ou Adobe Analytics, selon un planning ou à la demande.',
    'Your own AI assistant connects to the QUANTI: MCP server, which runs read-only queries on your data warehouse and builds live dashboards.':
        'Votre propre assistant IA se connecte au serveur MCP QUANTI:, qui exécute des requêtes en lecture seule sur votre data warehouse et construit des tableaux de bord à jour.',
}


def tr(text):
    return FR.get(text, text) if LANG == 'fr' else text


def write(name, svg):
    os.makedirs(OUT[LANG], exist_ok=True)
    with open(os.path.join(OUT[LANG], name), 'w') as f:
        f.write(svg)


def tile(kind, x, y, s, fill):
    """One tile of the QUANTI: geometric pattern: square, disc or quarter disc."""
    if kind == 'sq':
        return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{fill}"/>'
    if kind == 'ci':
        return f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s / 2}" fill="{fill}"/>'
    corners = {
        'tl': f'M{x + s},{y} v{s} h-{s} A{s},{s} 0 0 1 {x + s},{y} Z',
        'tr': f'M{x},{y} A{s},{s} 0 0 1 {x + s},{y + s} h-{s} Z',
        'br': f'M{x},{y} h{s} A{s},{s} 0 0 1 {x},{y + s} Z',
        'bl': f'M{x},{y} h{s} v{s} A{s},{s} 0 0 1 {x},{y} Z',
    }
    return f'<path d="{corners[kind]}" fill="{fill}"/>'


# ------------------------------------------------------------------ covers
def cover(name, product, style, eyebrow, lines, footer):
    """style 'dark' (use cases, guides) or 'light' (features)."""
    p = PRODUCTS[product]
    eyebrow, footer, lines = tr(eyebrow), tr(footer), [tr(line) for line in lines]
    dark = style == 'dark'
    w, h, s = 1600, 900, 180
    bg = BASE[950] if dark else BASE[50]
    fg = WHITE if dark else BASE[950]
    muted = BASE[400] if dark else BASE[500]
    neutral = [BASE[800], BASE[900]] if dark else [BASE[200], BASE[100]]

    # Pattern: 4 columns on the right, drawn from the file name so it never changes.
    rng = random.Random(name)
    colors = p['shades'] + p['shades'][:2] + neutral
    tiles, last = [], None
    for row in range(5):
        for col in range(4):
            if col == 0 and row in (0, 4):
                continue
            if col == 0 and rng.random() < 0.4:
                continue
            kind = rng.choice(['sq', 'ci', 'tl', 'tr', 'br', 'bl', 'tl', 'br'])
            fill = rng.choice([c for c in colors if c != last])
            last = fill
            tiles.append(tile(kind, w - (4 - col) * s, row * s, s, fill))

    longest = max(len(line) for line in lines)
    size = int(min(132, 740 / (longest * 0.56)))
    step = int(size * 1.14)
    y0 = 470 - (len(lines) - 1) * step // 2
    title = ''.join(
        f'<text x="96" y="{y0 + i * step}" font-family="{SANS}" font-size="{size}" '
        f'font-weight="500" letter-spacing="-3" fill="{fg}">{line}</text>'
        for i, line in enumerate(lines))
    ew = 60 + len(eyebrow) * 43
    write(name, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{eyebrow}: {' '.join(lines)}">
  <rect width="{w}" height="{h}" fill="{bg}"/>
  {chr(10).join('  ' + t for t in tiles).strip()}
  <rect x="96" y="120" width="{ew}" height="92" rx="46" fill="{p['shades'][0]}"/>
  <text x="{96 + ew / 2}" y="184" text-anchor="middle" font-family="{MONO}" font-size="52" letter-spacing="7" fill="{p['on']}">{eyebrow}</text>
  {title}
  <text x="96" y="790" font-family="{MONO}" font-size="50" letter-spacing="6" fill="{muted}">{footer}</text>
</svg>
''')


COVERS = [
    # file, product, style, eyebrow, title lines, footer
    ('usecase_margin_google_ads', 'track', 'dark', 'USE CASE', ['Bid on', 'profit margin'], 'GOOGLE ADS'),
    ('usecase_all_track', 'track', 'dark', 'USE CASES', ['All Track', 'use cases'], 'STEP BY STEP'),
    ('feature_enrichment', 'track', 'light', 'FEATURE', ['Enrichment'], 'SERVER-SIDE TAGGING'),
    ('feature_tracking_templates', 'track', 'light', 'FEATURE', ['Tracking', 'Templates'], 'AD URLS'),

    ('guide_webhook_shopify', 'connect', 'dark', 'GUIDE', ['Shopify events', 'in real time'], 'WEBHOOKS'),
    ('guide_webhook_custom', 'connect', 'dark', 'GUIDE', ['Any tool,', 'by webhook'], 'WEBHOOKS'),
    ('guide_market_insights', 'connect', 'dark', 'GUIDE', ['Weather and', 'calendar data'], 'MARKET INSIGHTS'),
    ('feature_insertion_strategies', 'connect', 'light', 'FEATURE', ['Insertion', 'strategies'], 'YOUR TABLES'),
    ('feature_data_concepts', 'connect', 'light', 'FEATURE', ['Data', 'concepts'], 'DATES AND KEYS'),

    ('feature_snowflake_security', 'store', 'light', 'FEATURE', ['Security', 'and costs'], 'SNOWFLAKE'),
    ('feature_configure_gcp', 'store', 'light', 'FEATURE', ['Configure', 'GCP'], 'BIGQUERY'),

    ('guide_google_ads_conversions', 'activate', 'dark', 'GUIDE', ['Offline', 'conversions'], 'GOOGLE ADS'),
    ('guide_meta_audiences', 'activate', 'dark', 'GUIDE', ['Customer', 'audiences'], 'META'),
    ('guide_meta_capi', 'activate', 'dark', 'GUIDE', ['Server-side', 'events'], 'META CONVERSIONS API'),
    ('feature_full_resync', 'activate', 'light', 'FEATURE', ['Full resync'], 'REVERSE CONNECTORS'),
    ('feature_sync_schedule', 'activate', 'light', 'FEATURE', ['Sync', 'schedule'], 'DATA REFRESH'),

    ('guide_ask_your_data', 'ask-ai', 'dark', 'GUIDE', ['Ask your data', 'in plain words'], 'MCP SERVER'),
    ('guide_dashboards', 'ask-ai', 'dark', 'GUIDE', ['Dashboards', 'from a prompt'], 'DASHBOARDS'),
    ('guide_saved_analyses', 'ask-ai', 'dark', 'GUIDE', ['Reusable', 'analyses'], 'USE CASES'),
]


# ------------------------------------------------------------------ diagrams
W, H = 1600, 720
COL_X = {'left': (72, 364), 'mid': (540, 460), 'right': (1168, 360)}


def diagram(product, eyebrows, nodes, links, alt, extra=None):
    """nodes: {id: (column, title, subtitle, mono or None)}; the 'mid' column is the product.
    links: [(from, to, start offset, end offset)], offsets in px from the node centre.
    extra: function(theme) -> extra SVG (used by Track for the Enrichment arrow)."""
    p = PRODUCTS[product]
    eyebrows = [tr(e) for e in eyebrows]
    nodes = {k: (c, tr(a), tr(b), tr(m) if m else None) for k, (c, a, b, m) in nodes.items()}
    alt = tr(alt)
    for dark in (False, True):
        t = {
            'dark': dark,
            'bg': BASE[900] if dark else BASE[50],
            'frame': BASE[800] if dark else BASE[200],
            'card': BASE[950] if dark else WHITE,
            'stroke': BASE[700] if dark else BASE[300],
            'fg': WHITE if dark else BASE[950],
            'muted': BASE[400] if dark else BASE[500],
            'flow': p['line'][1] if dark else p['line'][0],
        }
        # Lay the nodes out: each column is centred vertically.
        cols = {}
        for nid, (col, *_rest) in nodes.items():
            cols.setdefault(col, []).append(nid)
        box = {}
        for col, ids in cols.items():
            n = len(ids)
            ht = 200 if n == 1 else (180 if n == 2 else 140)
            gap = 130 if n == 2 else 34
            top = 150 + (490 - (n * ht + (n - 1) * gap)) / 2
            for i, nid in enumerate(ids):
                x, wd = COL_X[col]
                box[nid] = (x, top + i * (ht + gap), wd, ht)

        parts = []
        for x, text in zip((72, 540, 1168), eyebrows):
            parts.append(f'<text x="{x}" y="92" font-family="{MONO}" font-size="24" '
                         f'letter-spacing="4" fill="{t["muted"]}">{text}</text>')
        for a, b, so, eo in links:
            ax, ay, aw, ah = box[a]
            bx, by, _bw, bh = box[b]
            x1, y1, x2, y2 = ax + aw, ay + ah / 2 + so, bx - 12, by + bh / 2 + eo
            mx = (x1 + x2) / 2
            parts.append(f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" '
                         f'stroke="{t["flow"]}" stroke-width="4" marker-end="url(#f)"/>')
            parts.append(f'<circle cx="{x1}" cy="{y1}" r="8" fill="{t["flow"]}"/>')
        if extra:
            parts.append(extra(t))
        for nid, (col, title, sub, mono) in nodes.items():
            x, y, wd, ht = box[nid]
            prod = col == 'mid'
            fill = p['shades'][0] if prod else t['card']
            tfill = p['on'] if prod else t['fg']
            sfill = p['on'] if prod else t['muted']
            stroke = '' if prod else f' stroke="{t["stroke"]}" stroke-width="2"'
            lines = 2 + (1 if mono else 0)
            ty = y + ht / 2 - (lines - 1) * 19 + 11
            parts.append(f'<rect x="{x}" y="{y}" width="{wd}" height="{ht}" fill="{fill}"{stroke}/>')
            if not prod:
                parts.append(f'<rect x="{x}" y="{y}" width="8" height="{ht}" fill="{t["stroke"]}"/>')
            tsize = int(min(32, (wd - 64) / (len(title) * 0.54)))
            ssize = int(min(23, (wd - 64) / (len(sub) * 0.5)))
            parts.append(f'<text x="{x + 40}" y="{ty}" font-family="{SANS}" font-size="{tsize}" '
                         f'font-weight="500" fill="{tfill}">{title}</text>')
            ty += 38
            if mono:
                parts.append(f'<text x="{x + 40}" y="{ty}" font-family="{MONO}" font-size="23" '
                             f'fill="{tfill}">{mono}</text>')
                ty += 36
            parts.append(f'<text x="{x + 40}" y="{ty}" font-family="{SANS}" font-size="{ssize}" '
                         f'fill="{sfill}" opacity="{0.85 if prod else 1}">{sub}</text>')

        body = '\n  '.join(parts)
        write(f'{product}-overview{"_dark" if dark else ""}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">
  <defs>
    <marker id="f" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="6" markerHeight="6" orient="auto"><path d="M1,1 L11,6 L1,11 Z" fill="{t['flow']}"/></marker>
  </defs>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="{t['bg']}" stroke="{t['frame']}" stroke-width="2"/>
  {tile('tl', W - 181, H - 181, 180, t['frame'])}
  {tile('br', 1, 1, 180, t['frame'])}
  {body}
</svg>
''')


def track_enrichment(t):
    """Dashed arrow from the data warehouse back to the tagging server."""
    c = '#ff9570' if t['dark'] else '#ff340f'
    return f'''<defs><marker id="e" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="6" markerHeight="6" orient="auto"><path d="M1,1 L11,6 L1,11 Z" fill="{c}"/></marker></defs>
  <path d="M1230,460 C1230,385 1100,300 1014,300" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round" marker-end="url(#e)"/>
  <circle cx="1230" cy="460" r="8" fill="{c}"/>
  <rect x="1262" y="369" width="236" height="52" rx="26" fill="{c}"/>
  <text x="1380" y="404" text-anchor="middle" font-family="{MONO}" font-size="22" letter-spacing="4" fill="#ffffff">ENRICHMENT</text>'''


def main():
    global LANG
    for LANG in ('en', 'fr'):
        build()
    print('ok')


def build():
    for name, product, style, eyebrow, lines, footer in COVERS:
        cover(name + '.svg', product, style, eyebrow, lines, footer)

    diagram('track', ('YOUR SITE', 'TRACK', 'WHERE IT GOES'), {
        'site': ('left', 'Your site or app', 'web and app events', None),
        'sst': ('mid', 'Server-side tagging', 'your Tag Manager server container', 'tag.yoursite.com'),
        'tags': ('mid', 'Tracking tags', 'a JavaScript tag on your pages', None),
        'dest': ('right', 'GA4', 'and your other destinations', None),
        'dwh': ('right', 'Your data warehouse', 'hits, sessions, conversions', None),
    }, [('site', 'sst', -40, 0), ('site', 'tags', 40, 0), ('sst', 'dest', 0, 0), ('tags', 'dwh', 0, 0)],
        'Your site sends events to your own tagging server, which forwards them to GA4 and your other destinations. Tracking tags write events straight into your data warehouse. Enrichment lets your tags read your data warehouse.',
        track_enrichment)

    diagram('connect', ('YOUR TOOLS', 'CONNECT', 'WHERE IT LANDS'), {
        'tools': ('left', 'Your platforms', 'ads, analytics, sales, files', None),
        'events': ('left', 'Any other tool', 'events as they happen', None),
        'conn': ('mid', 'Connectors', 'syncs on a schedule', None),
        'hooks': ('mid', 'Real-time webhooks', 'a dedicated HTTPS endpoint', None),
        'dwh': ('right', 'Your data warehouse', 'ready-to-use tables', None),
    }, [('tools', 'conn', 0, 0), ('events', 'hooks', 0, 0), ('conn', 'dwh', 0, -40), ('hooks', 'dwh', 0, 40)],
        'Connectors sync the data of your platforms into your data warehouse on a schedule. Real-time webhooks receive events from any other tool on a dedicated HTTPS endpoint and write them into your data warehouse.')

    diagram('store', ('WHAT COMES IN', 'STORE', 'WHAT READS IT'), {
        'connect': ('left', 'Connect', 'your platforms and tools', None),
        'track': ('left', 'Track', 'your sites and apps', None),
        'dwh': ('mid', 'Your data warehouse', 'BigQuery, Snowflake or ClickHouse', 'managed or your own'),
        'activate': ('right', 'Activate', 'back to your platforms', None),
        'ask': ('right', 'Ask AI', 'your own AI assistant', None),
    }, [('connect', 'dwh', 0, -40), ('track', 'dwh', 0, 40), ('dwh', 'activate', -40, 0), ('dwh', 'ask', 40, 0)],
        'Connect and Track write into your data warehouse, which QUANTI: runs for you or which is your own BigQuery, Snowflake or ClickHouse. Activate and Ask AI read it.')

    diagram('activate', ('YOUR DATA', 'ACTIVATE', 'WHERE IT GOES'), {
        'dwh': ('left', 'Your data warehouse', 'a table or a view', None),
        'rev': ('mid', 'Reverse connectors', 'on a schedule or on demand', 'source, mapping, sync mode'),
        'gads': ('right', 'Google Ads', 'conversions and audiences', None),
        'meta': ('right', 'Meta', 'events and audiences', None),
        'ana': ('right', 'GA4 and Adobe', 'events and offline data', None),
    }, [('dwh', 'rev', 0, 0), ('rev', 'gads', -50, 0), ('rev', 'meta', 0, 0), ('rev', 'ana', 50, 0)],
        'A reverse connector reads a table or a view of your data warehouse and sends it to Google Ads, Meta, Google Analytics 4 or Adobe Analytics, on a schedule or on demand.')

    diagram('ask-ai', ('YOUR ASSISTANT', 'ASK AI', 'YOUR DATA'), {
        'ai': ('left', 'Your AI assistant', 'Claude, ChatGPT, Copilot', None),
        'mcp': ('mid', 'QUANTI: MCP server', 'read-only queries, OAuth 2.0', 'ai.quanti.io/mcp'),
        'dwh': ('right', 'Your data warehouse', 'queried directly', None),
        'dash': ('right', 'Dashboards', 'live, shareable pages', None),
    }, [('ai', 'mcp', 0, 0), ('mcp', 'dwh', -40, 0), ('mcp', 'dash', 40, 0)],
        'Your own AI assistant connects to the QUANTI: MCP server, which runs read-only queries on your data warehouse and builds live dashboards.')


if __name__ == '__main__':
    main()
