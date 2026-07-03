with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

import re
footer_matches = re.findall(r'(<footer.*?>.*?</footer>)', content, re.DOTALL)
print(f"Footers found: {len(footer_matches)}")
for i, f_content in enumerate(footer_matches):
    # Print first 500 chars and last 500 chars of footer
    print(f"\nFooter {i+1} (Length {len(f_content)}):")
    print(f_content[:800])
    print("...")
    print(f_content[-800:])
