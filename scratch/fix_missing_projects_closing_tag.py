with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

target = '<section id="history"'
replacement = '</section>\n<section id="history"'

if replacement not in content:
    content = content.replace(target, replacement, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Inserted missing </section> closing tag for #projects right before #history!")
