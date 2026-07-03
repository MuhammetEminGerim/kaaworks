with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

navbar_style_css = """/* Header Navbar Capsule - Exact Match with CTA Button (Burgundy & White Neuemontreal) */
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
}
.header__nav .header_link:hover div,
.header__list li a:hover div {
    opacity: 0.75 !important;
}
"""

if "Header Navbar Capsule - Exact Match" not in content:
    idx = content.find("/* Header CTA Button Styling")
    if idx != -1:
        content = content[:idx] + navbar_style_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Added header navbar burgundy & Neuemontreal styling.")
