import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the indicator CSS with a cleaner version - no border, matching border-radius
content = re.sub(
    r'/\* Header indicator: match bordo nav background \*/.*?(?=\n\n)',
    """/* Header indicator: clean pill on bordo */
.header__indicator {
    background-color: rgba(255, 255, 255, 0.18) !important;
    border: none !important;
    border-radius: 4rem !important;
    box-shadow: none !important;
}""",
    content,
    flags=re.DOTALL
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Indicator border removed, clean pill shape!")
