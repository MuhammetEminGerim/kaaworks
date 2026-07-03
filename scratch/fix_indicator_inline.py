with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Add inline style directly to the indicator HTML element
old = '<aside id="indicator" class="header__indicator">'
new = '<aside id="indicator" class="header__indicator" style="background-color: rgba(255,255,255,0.15) !important; border: none !important; box-shadow: none !important;">'

if old in content:
    content = content.replace(old, new)
    print("Inline style added to indicator element!")
else:
    print("Indicator element not found, searching...")
    import re
    m = re.search(r'<aside[^>]*indicator[^>]*>', content)
    if m:
        print("Found:", m.group(0)[:100])
    else:
        print("No aside indicator found at all")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
