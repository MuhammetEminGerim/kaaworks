with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

import re
match = re.search(r'(<section\s+[^>]*id="contact".*?</section>)', content, re.DOTALL)
if match:
    print(match.group(1)[:800])
    print("...")
    print(match.group(1)[-800:])
else:
    print("Not found")
