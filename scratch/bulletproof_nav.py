with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

bulletproof_nav_css = """/* Bulletproof Burgundy Navbar & Indicator Theme */
html body .header .header__nav,
html body[data-theme] .header .header__nav,
html body .header__nav,
.header__nav {
    background-color: #6B1D2F !important;
    background: #6B1D2F !important;
    border: 1px solid rgba(255, 255, 255, 0.22) !important;
    box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.55) !important;
    -webkit-backdrop-filter: none !important;
    backdrop-filter: none !important;
}

html body .header .header__nav .header__indicator,
html body[data-theme] .header .header__nav .header__indicator,
.header__indicator {
    background-color: rgba(0, 0, 0, 0.35) !important;
    background: rgba(0, 0, 0, 0.35) !important;
    border: 1px solid rgba(255, 255, 255, 0.15) !important;
    border-radius: 4rem !important;
}

html body .header .header__nav .header_link,
html body .header .header__nav .header_link div,
html body[data-theme] .header .header__nav .header_link div,
.header__nav .header_link,
.header__nav .header_link div,
.header__list li a div {
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-weight: 500 !important;
    font-size: 1.4rem !important;
    color: #FFFFFF !important;
    letter-spacing: 0.02em !important;
    opacity: 0.95 !important;
}

.header__nav .header_link:hover div,
.header__list li a:hover div {
    opacity: 0.75 !important;
    color: #FFFFFF !important;
}"""

# Replace previous Universal Burgundy CSS or insert at end of style block
if "Universal Burgundy & White Override" in content:
    idx_start = content.find("/* Header Navbar Capsule - Universal Burgundy")
    if idx_start == -1:
        idx_start = content.find("/* Bulletproof Burgundy")
    if idx_start != -1:
        idx_end = content.find(".header__list li a:hover div", idx_start)
        if idx_end != -1:
            idx_end = content.find("}", idx_end) + 1
            content = content[:idx_start] + bulletproof_nav_css + content[idx_end:]
else:
    idx_style = content.find("</style>")
    if idx_style != -1:
        content = content[:idx_style] + "\n" + bulletproof_nav_css + "\n" + content[idx_style:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated index.html with Bulletproof Burgundy Navbar & Indicator rules.")
