import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove the navbar CSS block we added
content = re.sub(
    r'/\* Navbar: Bordo background, white text \*/.*?(?=\n\.header__logo)',
    '',
    content,
    flags=re.DOTALL
)

# Restore logo to original burgundy color
content = content.replace(
    ".header__logo {\n    color: #FAF5F5 !important;\n}",
    ".header__logo {\n    color: #6B1D2F !important;\n}"
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Navbar reverted to original!")
