"""Generate the Track product page visuals (diagram + card covers) as SVG.

Usage: python3 gen_track_visuals.py <output_dir>
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

SANS = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Fira Code', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

BASE = {50: '#f9fafb', 100: '#f3f4f6', 200: '#e5e7eb', 300: '#d1d5db', 400: '#9ca3af',
        500: '#6b7280', 600: '#4b5563', 700: '#374151', 800: '#1f2937', 900: '#111827',
        950: '#030712'}
SCARLET = {300: '#ff9570', 500: '#ff340f', 700: '#c70e07', 900: '#7f0f0f', 950: '#450507'}
GREEN = '#10ff9c'
BLUE = {100: '#d6ebff', 300: '#88bdff', 500: '#3470ff', 700: '#103ffa'}


def tile(kind, x, y, s, fill):
    """One tile of the QUANTI: geometric pattern (square, disc, quarter discs)."""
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


def pattern(x0, y0, s, rows):
    """rows: list of lists of (kind, fill) or None."""
    out = []
    for r, row in enumerate(rows):
        for c, cell in enumerate(row):
            if cell:
                out.append(tile(cell[0], x0 + c * s, y0 + r * s, s, cell[1]))
    return '\n  '.join(out)


# ---------------------------------------------------------------- covers
def cover(name, eyebrow, lines, footer, palette, dark, rows):
    w, h, s = 1600, 900, 180
    bg = BASE[950] if dark else BASE[50]
    fg = '#ffffff' if dark else BASE[950]
    muted = BASE[400] if dark else BASE[500]
    title = ''.join(
        f'<text x="96" y="{410 + i * 150}" font-family="{SANS}" font-size="132" '
        f'font-weight="500" letter-spacing="-3" fill="{fg}">{line}</text>'
        for i, line in enumerate(lines))
    ew = 60 + len(eyebrow) * 43
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{eyebrow}: {' '.join(lines)}">
  <rect width="{w}" height="{h}" fill="{bg}"/>
  {pattern(w - 4 * s, 0, s, rows)}
  <rect x="96" y="120" width="{ew}" height="92" rx="46" fill="{palette['pill']}"/>
  <text x="{96 + ew / 2}" y="184" text-anchor="middle" font-family="{MONO}" font-size="52" letter-spacing="7" fill="{palette['pill_text']}">{eyebrow}</text>
  {title}
  <text x="96" y="790" font-family="{MONO}" font-size="50" letter-spacing="6" fill="{muted}">{footer}</text>
</svg>
'''
    (OUT / name).write_text(svg)


def scarlet_rows(v):
    a, b, c, d, g = SCARLET[500], SCARLET[700], SCARLET[900], SCARLET[950], GREEN
    if v == 1:
        return [[None, ('tl', c), ('sq', b), ('tr', a)],
                [('tl', d), ('ci', a), ('br', c), ('sq', d)],
                [('sq', c), ('br', b), ('tl', g), ('ci', b)],
                [('bl', b), ('sq', d), ('tr', a), ('sq', c)],
                [None, ('tr', c), ('sq', b), ('bl', a)]]
    return [[None, ('sq', d), ('tl', a), ('ci', c)],
            [('tl', c), ('tr', b), ('sq', d), ('br', a)],
            [('ci', b), ('sq', a), ('bl', c), ('tl', d)],
            [('br', d), ('tl', g), ('ci', a), ('sq', b)],
            [None, ('bl', c), ('sq', d), ('tr', b)]]


def blue_rows(v, dark):
    a, b, c, d = BLUE[700], BLUE[500], BLUE[300], BLUE[100]
    e = BASE[800] if dark else BASE[200]
    if v == 1:
        return [[None, None, ('tl', d), ('sq', c)],
                [None, ('tl', e), ('ci', b), ('br', a)],
                [None, ('sq', d), ('tr', a), ('sq', e)],
                [None, ('bl', c), ('sq', e), ('ci', b)],
                [None, None, ('tr', d), ('bl', a)]]
    return [[None, None, ('sq', e), ('tr', a)],
            [None, ('tl', c), ('br', b), ('sq', d)],
            [None, ('ci', a), ('sq', e), ('tl', c)],
            [None, ('sq', e), ('tl', d), ('ci', b)],
            [None, None, ('br', a), ('sq', e)]]


USE_CASE = {'pill': SCARLET[500], 'pill_text': '#ffffff'}
for dark in (False, True):
    sfx = '_dark' if dark else ''
    cover(f'usecase_margin_google_ads{sfx}.svg', 'USE CASE', ['Bid on', 'profit margin'],
          'GOOGLE ADS', USE_CASE, True, scarlet_rows(1))
    cover(f'usecase_all_track{sfx}.svg', 'USE CASES', ['All Track', 'use cases'],
          'STEP BY STEP', USE_CASE, True, scarlet_rows(2))
    feature = {'pill': BLUE[700], 'pill_text': '#ffffff'}
    cover(f'feature_enrichment{sfx}.svg', 'FEATURE', ['Enrichment'],
          'SERVER-SIDE TAGGING', feature, dark, blue_rows(1, dark))
    cover(f'feature_tracking_templates{sfx}.svg', 'FEATURE', ['Tracking', 'Templates'],
          'AD URLS', feature, dark, blue_rows(2, dark))


# ---------------------------------------------------------------- diagram
def diagram(name, dark):
    w, h = 1600, 720
    bg = BASE[900] if dark else BASE[50]
    frame = BASE[800] if dark else BASE[200]
    card = BASE[950] if dark else '#ffffff'
    card_stroke = BASE[700] if dark else BASE[300]
    fg = '#ffffff' if dark else BASE[950]
    muted = BASE[400] if dark else BASE[500]
    flow = BLUE[300] if dark else BLUE[700]
    enrich = SCARLET[300] if dark else SCARLET[500]

    def eyebrow(x, text):
        return (f'<text x="{x}" y="92" font-family="{MONO}" font-size="24" '
                f'letter-spacing="4" fill="{muted}">{text}</text>')

    def node(x, y, wd, ht, title, sub, mono=None, product=False):
        fill = BLUE[700] if product else card
        stroke = '' if product else f' stroke="{card_stroke}" stroke-width="2"'
        tfill = '#ffffff' if product else fg
        sfill = BLUE[100] if product else muted
        lines = 2 + (1 if mono else 0)
        ty = y + ht / 2 - (lines - 1) * 19 + 11
        parts = [f'<rect x="{x}" y="{y}" width="{wd}" height="{ht}" fill="{fill}"{stroke}/>']
        if not product:
            parts.append(f'<rect x="{x}" y="{y}" width="8" height="{ht}" fill="{card_stroke}"/>')
        parts.append(f'<text x="{x + 40}" y="{ty}" font-family="{SANS}" font-size="32" '
                     f'font-weight="500" fill="{tfill}">{title}</text>')
        ty += 38
        if mono:
            parts.append(f'<text x="{x + 40}" y="{ty}" font-family="{MONO}" font-size="23" '
                         f'fill="{GREEN if product else flow}">{mono}</text>')
            ty += 36
        parts.append(f'<text x="{x + 40}" y="{ty}" font-family="{SANS}" font-size="23" '
                     f'fill="{sfill}">{sub}</text>')
        return '\n  '.join(parts)

    def link(d, color, dashed=False):
        dash = ' stroke-dasharray="4 12" stroke-linecap="round"' if dashed else ''
        mk = 'e' if dashed else 'f'
        return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="4"{dash} '
                f'marker-end="url(#{mk})"/>')

    def dot(x, y, color):
        return f'<circle cx="{x}" cy="{y}" r="8" fill="{color}"/>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Your site sends events to your own tagging server, which forwards them to GA4 and your other destinations. Tracking tags write events straight into your data warehouse. Enrichment lets your tags read your data warehouse.">
  <defs>
    <marker id="f" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="6" markerHeight="6" orient="auto"><path d="M1,1 L11,6 L1,11 Z" fill="{flow}"/></marker>
    <marker id="e" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="6" markerHeight="6" orient="auto"><path d="M1,1 L11,6 L1,11 Z" fill="{enrich}"/></marker>
  </defs>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="{bg}" stroke="{frame}" stroke-width="2"/>
  {tile('tl', w - 181, h - 181, 180, frame)}
  {tile('br', 1, 1, 180, frame)}

  {eyebrow(72, 'YOUR SITE')}
  {eyebrow(540, 'TRACK')}
  {eyebrow(1168, 'WHERE IT GOES')}

  {link('M392,360 C470,360 462,240 528,240', flow)}
  {link('M392,440 C470,440 462,560 528,560', flow)}
  {link('M1000,240 L1156,240', flow)}
  {link('M1000,560 L1156,560', flow)}
  {link('M1230,470 C1230,392 1100,310 1014,310', enrich, True)}
  {dot(392, 360, flow)}
  {dot(392, 440, flow)}
  {dot(1000, 240, flow)}
  {dot(1000, 560, flow)}
  {dot(1230, 470, enrich)}

  {node(72, 310, 320, 180, 'Your site or app', 'web and app events')}
  {node(540, 140, 460, 200, 'Server-side tagging', 'your Tag Manager server container', 'tag.yoursite.com', True)}
  {node(540, 470, 460, 180, 'Tracking tags', 'a JavaScript tag on your pages', None, True)}
  {node(1168, 150, 360, 180, 'GA4', 'and your other destinations')}
  {node(1168, 470, 360, 180, 'Your data warehouse', 'hits, sessions, conversions')}

  <rect x="1262" y="374" width="236" height="52" rx="26" fill="{enrich}"/>
  <text x="1380" y="409" text-anchor="middle" font-family="{MONO}" font-size="22" letter-spacing="4" fill="#ffffff">ENRICHMENT</text>
</svg>
'''
    (OUT / name).write_text(svg)


diagram('track-overview.svg', False)
diagram('track-overview_dark.svg', True)
print('ok')
