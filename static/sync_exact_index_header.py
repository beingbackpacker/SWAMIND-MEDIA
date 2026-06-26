import re
from pathlib import Path

source = Path('index.html').read_text(encoding='utf-8')

header_html_match = re.search(r'<header>[\s\S]*?</header>', source, re.S)
if not header_html_match:
    raise SystemExit('Unable to find header HTML block in index.html')
header_html = header_html_match.group(0)

header_css_match = re.search(r'header\s*\{[\s\S]*?\.dropdown-menu a\[aria-current="page"\]\s*\{[\s\S]*?\}', source, re.S)
if not header_css_match:
    raise SystemExit('Unable to find canonical header CSS block in index.html')
header_css = header_css_match.group(0).rstrip() + '\n\n'

header_css_pattern = re.compile(r'header\s*\{[\s\S]*?\.dropdown-menu a\[aria-current="page"\]\s*\{[\s\S]*?\}', re.S)

updated = []
missing = []

for path in sorted(Path('.').glob('*.html')):
    text = path.read_text(encoding='utf-8')
    original = text

    if '</header>' in text:
        text = re.sub(r'<header>[\s\S]*?</header>', header_html, text, count=1, flags=re.S)

    if header_css_pattern.search(text):
        text = header_css_pattern.sub(header_css, text, count=1)
    else:
        missing.append((path.name, 'no header css block'))
        continue

    if text != original:
        path.write_text(text, encoding='utf-8')
        updated.append(path.name)

print('UPDATED', len(updated), updated)
if missing:
    print('MISSING', missing)
