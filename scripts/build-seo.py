#!/usr/bin/env python3
"""Build crawlable study pages and metadata without a runtime/build dependency."""
import argparse
import datetime
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

import portal_page as page

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / 'seo-config.json').read_text())
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--site-url', default='https://iitm-scholar-hub.pages.dev/notes/weekwise-MAD2/', help='Published HTTPS URL, including the project path')
parser.add_argument('--lastmod', default=datetime.date.today().isoformat(), help='Sitemap <lastmod> date (YYYY-MM-DD); defaults to today')
args = parser.parse_args()
BASE = args.site_url.rstrip('/') + '/'
url = urlsplit(BASE)
if url.scheme != 'https' or not url.netloc or url.query or url.fragment:
    parser.error('--site-url must be an absolute HTTPS URL without a query or fragment')
WEEKS = CONFIG['weeks']
esc = html.escape
HUB = {'@type': 'Organization', 'name': 'IITM Scholar Hub', 'url': 'https://iitm-scholar-hub.pages.dev/'}
SUBJECT_LINKS = ['https://shiva-yadav-ds.github.io/WeekWise-BusinessAnalytics-Questions/', 'https://shiva-yadav-ds.github.io/MLT_weekwise_questions/', 'https://shiva-yadav-ds.github.io/MLP-WeekWise-Pyqs/', 'https://shiva-yadav-ds.github.io/intro-dl-and-genai-WeekWise-Pyq/', 'https://shiva-yadav-ds.github.io/Mad-1-WeekWise-Pyqs/', 'https://shiva-yadav-ds.github.io/Java-WeekWise-Pyqs/', 'https://shiva-yadav-ds.github.io/System-Commands-WeekWise-Pyqs/', 'https://shiva-yadav-ds.github.io/BDM-WeekWise-Pyqs/', 'https://23f3004032.github.io/MLF/', 'https://drive.google.com/drive/folders/16rXtil7VPZmqKIHI9Njrr5WKjwjy8Cyd']
PDF = 'output/pdf/Application_Development_2_week_{i}_QP.pdf'


def schema_script(graph, extra=None):
    value = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2)
    # one-line properties placed right after the node's "@id" line, e.g. the Scholar Hub publisher
    for node_id, props in (extra or {}).items():
        anchor = f'      "@id": {json.dumps(node_id)},\n'
        assert value.count(anchor) == 1, node_id
        lines = ''.join(f'      {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)},\n' for k, v in props.items())
        value = value.replace(anchor, anchor + lines)
    return '<script type="application/ld+json">\n' + value.replace('<', '\\u003c') + '\n</script>'


def head(title, description, path, graph, kind='website', extra=None):
    canonical = BASE + path
    image = BASE + 'assets/appdev2-social.png'
    home = kind == 'website'                     # the reader opens on the homepage: it needs PDF.js
    cdn = '  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>\n' if home else ''
    return f'''  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description, quote=True)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="author" content="Shiva Yadav">
  <meta name="theme-color" content="#f7f8f5">
  <meta name="color-scheme" content="light">
  <link rel="canonical" href="{esc(canonical, quote=True)}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="{kind}">
  <meta property="og:locale" content="en_IN">
  <meta property="og:url" content="{esc(canonical, quote=True)}">
  <meta property="og:site_name" content="IITM Scholar Hub">
  <meta property="og:title" content="{esc(title, quote=True)}">
  <meta property="og:description" content="{esc(description, quote=True)}">
  <meta property="og:image" content="{esc(image, quote=True)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="IITM APP DEV-2 Week Wise Questions — Application Development-2, Weeks 1–12">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title, quote=True)}">
  <meta name="twitter:description" content="{esc(description, quote=True)}">
  <meta name="twitter:image" content="{esc(image, quote=True)}">
  <meta name="twitter:image:alt" content="IITM APP DEV-2 Week Wise Questions — Application Development-2, Weeks 1–12">
{cdn}  {page.style_links()}
  {schema_script(graph, extra)}'''


def replace_block(document, name, value):
    pattern = rf'(<!-- SEO:{name}:START -->).*?(<!-- SEO:{name}:END -->)'
    updated, n = re.subn(pattern, lambda m: m[1] + '\n' + value + '\n        ' + m[2], document, flags=re.S)
    if n != 1:
        raise ValueError(f'Expected one {name} block, found {n}')
    return updated


items = []
for w in WEEKS:
    i = w['id']
    if not w['count'] or not (ROOT / 'output' / 'pdf' / f'Application_Development_2_week_{i}_QP.pdf').is_file():
        raise ValueError(f'Missing Week {i} question count or PDF')
    items.append({'@type': 'ListItem', 'position': i, 'name': f'IITM APP DEV-2 Week {i}: {w["topic"]}', 'url': BASE + f'week-{i}.html'})

home_title = 'IITM APP DEV-2 Week Wise Questions & PYQs | IITM Scholar Hub'
home_desc = 'Practice IITM Application Development-2 (APP DEV-2) with week wise questions and PYQ PDFs for Weeks 1–12. Includes answer keys for IIT Madras BS Data Science revision.'
home_graph = [
    {'@type': 'WebSite', '@id': BASE + '#website', 'url': BASE, 'name': 'IITM APP DEV-2 Week Wise Questions', 'alternateName': 'Application Development-2 Question Portal', 'inLanguage': 'en'},
    {'@type': 'CollectionPage', '@id': BASE + '#collection', 'url': BASE, 'name': home_title, 'description': home_desc, 'isPartOf': {'@id': BASE + '#website'}, 'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': items}}
]

ROWS = [{'id': w['id'], 'label': f"Week {w['id']}", 'topic': w['topic'], 'count': f"{w['count']} question{'' if w['count'] == 1 else 's'}"} for w in WEEKS]

home = (ROOT / 'index.html').read_text()
home_extra = {BASE + '#collection': {'significantLink': SUBJECT_LINKS, 'publisher': HUB}}
for name, value in [('HEAD', head(home_title, home_desc, '', home_graph, extra=home_extra)), ('CARDS', page.week_rows(ROWS))]:
    home = replace_block(home, name, value)
(ROOT / 'index.html').write_text(home)

for w in WEEKS:
    i = w['id']
    path = f'week-{i}.html'
    title = f'IITM APP DEV-2 Week {i} Questions | {w["topic"]}'
    desc = f'Practice IITM APP DEV-2 Week {i}: {w["topic"]}. Browse {w["count"]} numbered questions with answer keys, topic guidance and a downloadable Application Development-2 PDF.'
    graph = [
        {'@type': 'LearningResource', '@id': BASE + path + '#resource', 'url': BASE + path, 'name': title, 'description': desc, 'inLanguage': 'en', 'learningResourceType': 'Question bank', 'educationalUse': 'Practice and revision', 'isAccessibleForFree': True, 'about': [{'@type': 'Thing', 'name': t} for t in w['topics']], 'author': {'@type': 'Person', 'name': 'Shiva Yadav'}, 'audience': {'@type': 'EducationalAudience', 'educationalRole': 'student'}, 'encoding': {'@type': 'MediaObject', 'contentUrl': BASE + PDF.format(i=i), 'encodingFormat': 'application/pdf'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'IITM APP DEV-2 Week Wise Questions', 'item': BASE}, {'@type': 'ListItem', 'position': 2, 'name': f'Week {i}: {w["topic"]}', 'item': BASE + path}]}
    ]
    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
{head(title, desc, path, graph, 'article', {BASE + path + '#resource': {'publisher': HUB}})}
</head>
""" + page.week_page(
        'MAD-2', 'Application Development-2', ROWS[WEEKS.index(w)], ROWS,
        meta=f"""{w['count']} questions · PDF with answer keys · Free to read and download""",
        summary=w['summary'],
        pdf=PDF.format(i=i),
        note='The complete question statements, options, numerical data and any supporting graphs or tables are in the PDF. Shared comprehension data is included with the relevant questions. Answer keys are included for checking your attempt; these are not full worked solutions.',
        topics=w['topics'], guide=w['guide'],
        approach='Attempt the questions using the assumptions and notation stated in each problem. For short-answer questions, round only at the final step to the requested precision. Check the provided key after solving and revisit the relevant concept when an answer differs.')
    (ROOT / path).write_text(document)

entries = [('', '1.0')] + [(f'week-{w["id"]}.html', '0.8') for w in WEEKS]
sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path, priority in entries:
    sitemap += ['  <url>', f'    <loc>{esc(BASE + path)}</loc>', f'    <lastmod>{args.lastmod}</lastmod>', '    <changefreq>monthly</changefreq>', f'    <priority>{priority}</priority>', '  </url>']
(ROOT / 'sitemap.xml').write_text('\n'.join(sitemap + ['</urlset>']) + '\n')
(ROOT / 'robots.txt').write_text(f'# Crawlers read robots.txt at the host root; for GitHub project Pages,\n# also submit this sitemap directly in Google Search Console.\nUser-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
print(f'Generated homepage metadata, 12 week pages and {len(entries)} sitemap entries for {BASE}')
