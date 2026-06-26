import re
from pathlib import Path

canonical_css = '''header {
    background: rgba(255, 255, 255, 0.96);
    backdrop-filter: blur(18px);
    box-shadow: 0 2px 18px rgba(15, 23, 42, 0.08);
    position: sticky;
    top: 0;
    z-index: 1000;
}

.navbar {
    max-width: 1108px;
    margin: 0 auto;
    padding: 0 5%;
    min-height: 120px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
}

.logo {
    display: inline-flex;
    align-items: center;
    gap: 0.75rem;
    font-size: 1.6rem;
    font-weight: 700;
    color: var(--primary-blue);
    letter-spacing: 0.05em;
}

.logo img {
    max-height: 72px;
    width: auto;
    display: block;
}

.nav-links {
    display: flex;
    align-items: center;
    gap: 1.8rem;
    list-style: none;
    margin-left: auto;
}

.nav-links li {
    position: relative;
}

.nav-links a,
.dropdown-toggle {
    color: var(--text-color);
    font-weight: 500;
    transition: color 0.25s ease;
}

.nav-links a:hover,
.dropdown-toggle:hover,
.nav-links a.active {
    color: var(--light-blue);
}

.nav-links a {
    position: relative;
}

.nav-links a::after {
    content: '';
    position: absolute;
    left: 0;
    bottom: -4px;
    width: 100%;
    height: 2px;
    background: var(--light-blue);
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 0.25s ease;
}

.nav-links a:hover::after,
.nav-links a.active::after {
    transform: scaleX(1);
}

.contact-btn {
    background-color: var(--primary-blue);
    color: var(--white);
    padding: 0.9rem 1.7rem;
    border-radius: 999px;
    font-weight: 600;
    transition: background-color 0.3s ease, transform 0.3s ease;
}

.contact-btn:hover {
    background-color: #2563eb;
    transform: translateY(-1px);
}

.mobile-nav-toggle {
    display: none;
    width: 44px;
    height: 44px;
    border-radius: 14px;
    background: rgba(30, 64, 175, 0.08);
    color: var(--primary-blue);
    align-items: center;
    justify-content: center;
}

.dropdown {
    position: relative;
}

.dropdown-toggle {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
}

.dropdown-icon {
    transition: transform 0.3s ease;
}

.dropdown.show .dropdown-icon {
    transform: rotate(180deg);
}

.dropdown-menu {
    position: absolute;
    top: calc(100% + 0.8rem);
    left: 0;
    min-width: 220px;
    background: var(--white);
    border-radius: 18px;
    padding: 0.75rem 0;
    box-shadow: 0 26px 70px rgba(15, 23, 42, 0.14);
    opacity: 0;
    visibility: hidden;
    transform: translateY(10px);
    transition: opacity 0.2s ease, transform 0.2s ease;
    z-index: 20;
}

.dropdown.show .dropdown-menu,
.dropdown:hover .dropdown-menu,
.dropdown:focus-within .dropdown-menu {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
}

.dropdown-menu li {
    width: 100%;
}

.dropdown-menu a {
    display: block;
    padding: 0.95rem 1.2rem;
    color: var(--text-color);
    transition: background 0.2s ease, color 0.2s ease, padding-left 0.2s ease;
}

.dropdown-menu a:hover,
.dropdown-menu a:focus-visible {
    background: rgba(59, 130, 246, 0.08);
    color: var(--light-blue);
    padding-left: 1.35rem;
}

.dropdown-menu a.active,
.dropdown-menu a[aria-current="page"] {
    background: rgba(59, 130, 246, 0.14);
    color: var(--primary-blue);
    font-weight: 600;
}
'''

header_start = re.compile(r'header\s*\{', re.S)
end_markers = [r'/\* Page Title \*/', r'/\* Hero \*/', r'\.hero', r'\.page-title', r'\.section', r'\.hero-copy', r'\.services-grid', r'\.footer-grid']
updated_files = []

for path in sorted(Path('.').glob('*.html')):
    if path.name == 'index.html':
        continue
    text = path.read_text(encoding='utf-8')
    start_match = header_start.search(text)
    if not start_match:
        print(f'No header block found in {path.name}')
        continue

    start = start_match.start()
    end = None
    for marker in end_markers:
        marker_match = re.search(marker, text[start:])
        if marker_match:
            pos = start + marker_match.start()
            if end is None or pos < end:
                end = pos

    if end is None:
        print(f'No end marker found in {path.name}')
        continue

    new_text = text[:start] + canonical_css + text[end:]
    if new_text != text:
        path.write_text(new_text, encoding='utf-8')
        updated_files.append(path.name)

print(f'Updated {len(updated_files)} files: {updated_files}')
