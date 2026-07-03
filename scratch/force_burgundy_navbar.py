with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the media query restricted navbar CSS with a universal high-specificity burgundy rule
old_nav_css = """/* Header Navbar Capsule - Exact Match with CTA Button (Burgundy & White Neuemontreal) */
@media screen and (min-width: 992px) {
    .header__nav {
        background-color: #6B1D2F !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.35) !important;
    }
}

.header__nav .header_link,
.header__nav .header_link div,
.header__list li a div {
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-weight: 500 !important;
    font-size: 1.4rem !important;
    color: #FFFFFF !important;
    letter-spacing: 0.02em !important;
}"""

new_nav_css = """/* Header Navbar Capsule - Universal Burgundy & White Override (All themes & screens) */
html body .header .header__nav,
html body[data-theme] .header .header__nav,
html body .header__nav,
.header__nav {
    background-color: #6B1D2F !important;
    border: 1px solid rgba(255, 255, 255, 0.22) !important;
    box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.45) !important;
    -webkit-backdrop-filter: none !important;
    backdrop-filter: none !important;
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
}"""

if old_nav_css in content:
    content = content.replace(old_nav_css, new_nav_css)
else:
    # Fallback exact replacement
    idx = content.find("/* Header Navbar Capsule")
    if idx != -1:
        idx_end = content.find(".header__nav .header_link:hover div", idx)
        if idx_end != -1:
            content = content[:idx] + new_nav_css + "\n\n" + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied universal burgundy navbar background override.")
