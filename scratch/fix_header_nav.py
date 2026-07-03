import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

navbar_css = """
/* Header Nav: Bordo bg, white text */
.header__nav {
    background-color: #6B1D2F !important;
    border-radius: 100vw !important;
    padding: 0.6rem 2rem !important;
}
.header_link,
.header__item,
.header__item div {
    color: #FAF5F5 !important;
}
.header_link:hover,
.header_link:hover div {
    opacity: 0.75 !important;
}
"""

# Insert before .header__logo rule
target = ".header__logo {"
idx = content.find(target)
content = content[:idx] + navbar_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Header nav: bordo bg + white text applied!")
