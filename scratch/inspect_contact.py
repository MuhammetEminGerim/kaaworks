import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find occurrences of id="contact"
for m in re.finditer(r'id="contact"', content):
    start = max(0, m.start() - 150)
    end = min(len(content), m.end() + 250)
    print(f"Match at {m.start()}:")
    print(content[start:end])
    print("-" * 50)
