import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace existing indicator CSS with ultra-specific selector
content = re.sub(
    r'/\* Header indicator: clean pill on bordo \*/.*?box-shadow: none !important;\s*\}',
    """/* Header indicator: bordo nav uyumlu */
#indicator.header__indicator,
.header__indicator {
    background-color: rgba(255, 255, 255, 0.15) !important;
    border: none !important;
    border-color: transparent !important;
    box-shadow: none !important;
    outline: none !important;
}""",
    content,
    flags=re.DOTALL
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Indicator overridden with ID+class specificity!")
