import re
from pathlib import Path

new_header = '''    <header>
        <nav class="navbar">
            <a class="logo" href="index.html">
                <img src="images/swamind-logo.png" alt="SWAMIND DIGITAL logo">
            </a>
            <ul class="nav-links">
                <li><a href="index.html">Home</a></li>
                <li><a href="about.html">About Us</a></li>
                <li class="dropdown">
                    <button class="dropdown-toggle" aria-haspopup="true" aria-expanded="false" aria-controls="services-menu">
                        Services <span class="dropdown-icon">▾</span>
                    </button>
                    <ul id="services-menu" class="dropdown-menu" role="menu" aria-label="Services submenu">
                        <li><a href="services.html" role="menuitem">All Services</a></li>
                        <li><a href="seo.html" role="menuitem">SEO Optimization</a></li>
                        <li><a href="web-development.html" role="menuitem">Web Development</a></li>
                        <li><a href="social-media-marketing.html" role="menuitem">Social Media Marketing</a></li>
                        <li><a href="branding.html" role="menuitem">Branding & Design</a></li>
                        <li><a href="content-marketing.html" role="menuitem">Content Marketing</a></li>
                        <li><a href="email-marketing.html" role="menuitem">Email Marketing</a></li>
                        <li><a href="ui-ux.html" role="menuitem">UI/UX Design</a></li>
                        <li><a href="ppc.html" role="menuitem">PPC Advertising</a></li>
                    </ul>
                </li>
                <li><a href="case-studies.html">Case Studies</a></li>
                <li><a href="portfolio.html">Portfolio</a></li>
                <li><a href="contact.html">Contact Us</a></li>
                <li><a href="contact.html" class="contact-btn">Get Started</a></li>
            </ul>
            <button class="mobile-nav-toggle" aria-label="Toggle menu">☰</button>
        </nav>
    </header>\n'''
pattern = re.compile(r'<header>.*?</header>', re.S)
updated = []
for html_file in sorted(Path('.').glob('*.html')):
    path = html_file
    text = path.read_text(encoding='utf-8')
    match = pattern.search(text)
    if match:
        new_text = pattern.sub(new_header, text, count=1)
        if new_text != text:
            path.write_text(new_text, encoding='utf-8')
            updated.append(path.name)
    else:
        print(f'NO HEADER FOUND: {path.name}')
print(f'UPDATED {len(updated)} FILES: {updated}')
