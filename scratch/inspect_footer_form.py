import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'(<div[^>]*class="[^"]*raise-w[^"]*".*?</div>\s*</div>)', content, re.DOTALL)
if match:
    print("Found raise-w block:")
    print(match.group(1)[:1200])
    print("...")
    print(match.group(1)[-800:])
else:
    print("raise-w block not found")
