with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove the bad style block that turned the whole page burgundy
bad_style = """<style>
/* Seamless Burgundy Bottom Gap Fix (Inside Valid Style Tags) */
html, body, main, .page-w, #container {
    background-color: #6B1D2F !important;
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
}
html.lenis, body[data-theme] {
    background-color: #6B1D2F !important;
}
footer.s.is--footer {
    margin-bottom: 0 !important;
    padding-bottom: 3rem !important;
    width: 100% !important;
}
</style>
"""

content = content.replace(bad_style, "")

# Also let's check if any other Seamless Burgundy style exists and remove it
if "Seamless Burgundy" in content:
    import re
    content = re.sub(r'<style>\s*/\* Seamless Burgundy.*?</style>', '', content, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Removed burgundy background leak cleanly.")
