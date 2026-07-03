import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Apply absolute inline !important style to <nav id="headerNav" ...>
nav_style = 'style="background-color: #6B1D2F !important; background: #6B1D2F !important; border: 1px solid rgba(255, 255, 255, 0.22) !important; box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.55) !important; -webkit-backdrop-filter: none !important; backdrop-filter: none !important;"'

if 'id="headerNav"' in content:
    # Remove any existing style attribute from headerNav
    content = re.sub(r'(<nav id="headerNav"[^>]*?)\s+style="[^"]*"', r'\1', content)
    content = re.sub(r'(<nav id="headerNav"[^>]*?)>', r'\1 ' + nav_style + '>', content)

# 2. Apply absolute inline !important style to <aside id="indicator" ...>
indicator_style = 'style="background-color: rgba(0, 0, 0, 0.4) !important; background: rgba(0, 0, 0, 0.4) !important; border: 1px solid rgba(255, 255, 255, 0.15) !important; border-radius: 4rem !important; box-shadow: none !important;"'
if 'id="indicator"' in content:
    content = re.sub(r'(<aside id="indicator"[^>]*?)\s+style="[^"]*"', r'\1', content)
    content = re.sub(r'(<aside id="indicator"[^>]*?)>', r'\1 ' + indicator_style + '>', content)

# 3. Apply inline color to every header_link div
content = re.sub(r'<div nav__item="">', r'<div nav__item="" style="color: #FFFFFF !important; font-family: Neuemontreal, Arial, sans-serif !important; font-weight: 500 !important; font-size: 1.4rem !important; opacity: 0.95 !important;">', content)
# Clean up duplicate styles if ran twice
content = re.sub(r'(<div nav__item=""[^>]*?)\s+style="[^"]*"\s+style="[^"]*"', r'\1 style="color: #FFFFFF !important; font-family: Neuemontreal, Arial, sans-serif !important; font-weight: 500 !important; font-size: 1.4rem !important; opacity: 0.95 !important;"', content)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Inline !important styles successfully injected into HTML elements.")
