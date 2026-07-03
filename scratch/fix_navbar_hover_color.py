with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

target = """.header__nav .header_link,
.header__nav .header_link div {
    color: #FFFFFF !important;
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-weight: 500 !important;
    font-size: 1.4rem !important;
}"""

replacement = """.header__nav .header_link,
.header__nav .header_link div {
    color: #FFFFFF !important;
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-weight: 500 !important;
    font-size: 1.4rem !important;
    transition: color 0.25s ease !important;
}
.header__nav .header_link:hover,
.header__nav .header_link:hover div {
    color: #6B1D2F !important;
}
.header__indicator {
    background-color: #FFFFFF !important;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.15) !important;
    border: none !important;
}"""

if target in content:
    content = content.replace(target, replacement, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated index.html navbar hover colors and indicator style!")
