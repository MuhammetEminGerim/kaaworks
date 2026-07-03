import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find and update the footer CSS block
old_footer_css = re.search(
    r'/\* Footer: reduce vertical spacing only \*/.*?(?=\n</style>)',
    content,
    flags=re.DOTALL
).group(0)

new_footer_css = """/* Footer: reduce vertical spacing & fix CTA gap */

/* Shrink the massive "Get in touch" CTA section (originally height:100vw = ~1920px!) */
.s.is--cta {
    height: 50vh !important;
    margin-top: -10rem !important;
    margin-bottom: -20rem !important;
}

/* Compact footer spacing */
.s.is--footer {
    padding-top: 6rem !important;
    padding-bottom: 2.5rem !important;
}
.footer-w {
    grid-row-gap: 5rem !important;
}
.footer {
    grid-row-gap: 4rem !important;
}

/* Kill any extra space below footer */
html, body {
    overflow-x: hidden;
}
"""

content = content.replace(old_footer_css, new_footer_css)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed CTA section height and footer spacing!")
