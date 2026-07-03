with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Change initial body data-theme from dark to light so there is no 2-second black screen flash
content = content.replace('<body data-module-load="" data-load="wrapper" data-theme="dark">', '<body data-module-load="" data-load="wrapper" data-theme="light">')

# 2. Prevent GSAP from hiding the header for 2.4s and hide preloader completely
instant_load_css = """/* Instant Light Load & Header Display Override */
html body,
body[data-theme] {
    background-color: #FAF5F5 !important;
}
.header {
    transform: none !important;
    opacity: 1 !important;
    visibility: visible !important;
}
.preloader,
.preloader_outer {
    display: none !important;
    opacity: 0 !important;
    pointer-events: none !important;
}
"""

if "Instant Light Load & Header Display Override" not in content:
    idx_style = content.find("</style>")
    if idx_style != -1:
        content = content[:idx_style] + "\n" + instant_load_css + "\n" + content[idx_style:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied instant light load & header display override.")
