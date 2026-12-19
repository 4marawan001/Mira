#!/usr/bin/env python3
"""Check public documentation links, images and current platform versions offline."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / 'README.md', *ROOT.glob('MIRA-*.md'), *(ROOT / 'docs').glob('*.md'), ROOT / 'updates/README.md', ROOT / 'updates/182/SOURCE.md']
errors = []
checked = 0

def anchors(path):
    found = set()
    counts = {}
    for title in re.findall(r'^#{1,6}\s+(.+)$', path.read_text(), re.M):
        slug = re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')
        n = counts.get(slug, 0)
        counts[slug] = n + 1
        found.add(slug + (f'-{n}' if n else ''))
    return found

for page in PAGES:
    body = page.read_text()
    # Ignore code examples: paths in examples describe external build checkouts.
    body = re.sub(r'```.*?```', '', body, flags=re.S)
    links = re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', body)
    links += re.findall(r'(?:href|src)="([^"]+)"', body)
    for raw in links:
        raw = raw.strip().strip('<>')
        url = urlsplit(raw)
        if url.scheme or url.netloc:
            continue
        target = (page.parent / unquote(url.path)).resolve() if url.path else page
        checked += 1
        if not target.exists():
            errors.append(f'{page.relative_to(ROOT)}: missing {raw}')
        elif url.fragment and target.suffix == '.md' and unquote(url.fragment) not in anchors(target):
            errors.append(f'{page.relative_to(ROOT)}: missing anchor {raw}')
    for tag in re.findall(r'<img\b[^>]*>', body):
        if not re.search(r'\balt="[^\"]+"', tag):
            errors.append(f'{page.relative_to(ROOT)}: image lacks useful alt text')
readme = (ROOT / 'README.md').read_text()
expected_links = (
    'v0.6.2/Mira-FireTV-209-universal.apk',
    'v0.6.2/Mira-iOS-iPadOS-204.ipa',
    'v0.6.2/Mira-macOS-arm64.dmg',
    'v0.6.2/Mira-macOS-x86_64.dmg',
    'v0.6.2/Mira-Android-204-arm64-v8a.apk',
)
for expected in expected_links:
    if expected not in readme:
        errors.append('README: missing release package ' + expected)
for page in (ROOT / 'README.md', ROOT / 'docs/INSTALL.md'):
    body = page.read_text()
    for code in ('6346914', '8262801'):
        if f'https://aftv.news/{code}' not in body:
            errors.append(f'{page.relative_to(ROOT)}: missing Downloader code {code}')
roadmap = (ROOT / 'MIRA-IMPROVEMENT-ROADMAP.md').read_text()
if [int(i) for i in re.findall(r'^(\d+)\. ', roadmap, re.M)] != list(range(1, 191)):
    errors.append('Roadmap steps must be 1 through 190 in order')
for link in re.findall(r'\]\((https://github.com/4marawan001/Mira/releases/download/[^)]+)\)', readme):
    if ' ' in link or link.count('/') != 8:
        errors.append('Malformed release link ' + link)
for path in (ROOT / '.github/ISSUE_TEMPLATE').glob('*.yml'):
    import json
    form = json.loads(path.read_text())
    ids = [row['id'] for row in form['body'] if 'id' in row]
    if len(set(ids)) != len(ids) or not {'device', 'build', 'steps', 'expected', 'actual'} <= set(ids):
        errors.append(f'Invalid issue fields in {path.name}')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print(f'Checked {len(PAGES)} Markdown pages and {checked} local links/images; current downloads match.')
