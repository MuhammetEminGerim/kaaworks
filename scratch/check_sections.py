import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find all sections inside div class="c"
c_idx = content.find('<div class="c">')
if c_idx != -1:
    print("Found <div class='c'>")
    sub = content[c_idx:]
    sections = re.findall(r'<(?:section|footer|div)[^>]+class=["\'][^"\']*(?:is--|footer|noise)[^"\']*["\'][^>]*>', sub)
    for s in sections[:20]:
        print(s)
