with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

gap_fix_css = """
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

if "Seamless Burgundy Bottom Gap Fix" not in content:
    content = content.replace("</head>", gap_fix_css + "</head>")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied gap fix CSS cleanly.")
