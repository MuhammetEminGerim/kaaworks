import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Add indicator override right after the existing header nav CSS block
indicator_css = """
/* Header indicator: match bordo nav background */
.header__indicator {
    background-color: rgba(255, 255, 255, 0.15) !important;
    border-color: rgba(255, 255, 255, 0.2) !important;
}
"""

# Insert after the existing header nav block
target = ".header_link:hover,\n.header_link:hover div {\n    opacity: 0.75 !important;\n}"
content = content.replace(target, target + "\n" + indicator_css)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Header indicator fixed - now subtle white glass on bordo!")
