with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

import re
match = re.search(r'(<footer.*?>.*?</footer>)', content, re.DOTALL)
if match:
    # Print the full footer using safe encoding output (convert non-ascii to ascii representation)
    safe_text = match.group(1).encode('ascii', 'xmlcharrefreplace').decode('ascii')
    print("Full footer length:", len(safe_text))
    # Write to a scratch file so we can view it
    with open("scratch/footer_full.txt", "w", encoding="utf-8") as out:
        out.write(match.group(1))
    print("Full footer saved to scratch/footer_full.txt")
else:
    print("Footer not found")
