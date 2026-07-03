import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

m = re.search(r'<header.*?</header>', content, re.DOTALL)
if m:
    with open("scratch/header_dump.txt", "w", encoding="utf-8") as f:
        f.write(m.group(0)[:1500])
    print("Header dumped")
