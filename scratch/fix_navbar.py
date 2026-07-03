import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Add navbar styling right before the existing .header__logo rule
navbar_css = """
/* Navbar: Bordo background, white text */
.header {
    background-color: #6B1D2F !important;
    color: #FAF5F5 !important;
}
.header__nav {
    background-color: #6B1D2F !important;
}
.header_link,
.header__item,
.header__item .header_link-text {
    color: #FAF5F5 !important;
}
.header_link:hover {
    opacity: 0.8 !important;
}
"""

# Insert before .header__logo rule
target = ".header__logo {"
idx = content.find(target)
content = content[:idx] + navbar_css + "\n" + content[idx:]

# Also make logo always white since navbar is now bordo
content = content.replace(
    ".header__logo {\n    color: #6B1D2F !important;\n}",
    ".header__logo {\n    color: #FAF5F5 !important;\n}"
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Navbar: bordo bg + white text applied!")
