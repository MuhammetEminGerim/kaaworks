with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Clean up the un-tagged raw text if present
raw_broken = """
/* Seamless Burgundy Bottom Gap Fix */
html {
    background-color: #6B1D2F !important;
}
body, main, #container {
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
}
footer.s.is--footer {
    margin-bottom: 0 !important;
    width: 100% !important;
}
"""
content = content.replace(raw_broken, "")

# Now insert it cleanly inside valid <style> tags right before </head>
proper_style_block = """<style>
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

content = content.replace("</head>", proper_style_block + "</head>")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Properly wrapped Burgundy bottom gap fix inside <style> tags!")
