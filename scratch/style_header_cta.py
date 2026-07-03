with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

header_cta_css = """/* Header CTA Button Styling - Burgundy Background & White Text */
.header__cta a.button,
.header__cta .button,
div.header__cta a.button.w-inline-block {
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
    border-color: #6B1D2F !important;
}
.header__cta a.button .button__text,
.header__cta a.button .button__text-inner,
.header__cta a.button div {
    color: #FFFFFF !important;
}
.header__cta a.button:hover {
    background-color: #541624 !important;
    border-color: #541624 !important;
}
"""

if "Header CTA Button Styling" not in content:
    idx = content.find("/* Prevent overscroll bar under footer */")
    if idx != -1:
        content = content[:idx] + header_cta_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Added header CTA button burgundy & white styling.")
