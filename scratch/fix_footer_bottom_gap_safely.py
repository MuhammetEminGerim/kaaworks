with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

safe_footer_fix = """<style>
/* Precise Safe Footer Bottom Alignment */
main, .page-w, #container {
    padding-bottom: 0 !important;
    margin-bottom: 0 !important;
}
footer.s.is--footer {
    margin-bottom: 0 !important;
    padding-bottom: 8rem !important;
}
</style>
"""

content = content.replace("</head>", safe_footer_fix + "</head>")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied safe footer bottom fix without changing site backgrounds.")
