with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Check if footer is not already commented out
if "<!-- <footer" not in content and "<footer" in content:
    idx_start = content.find("<footer")
    idx_end = content.find("</footer>", idx_start) + len("</footer>")
    
    footer_html = content[idx_start:idx_end]
    content = content[:idx_start] + "<!-- TEMPORARILY DISABLED FOOTER FOR TESTING\n" + footer_html + "\n-->" + content[idx_end:]

# Also ensure CSS hides it just in case
if "footer.s.is--footer {" in content:
    content = content.replace("footer.s.is--footer {", "footer.s.is--footer {\n    display: none !important;")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Footer has been disabled / removed from layout for testing.")
