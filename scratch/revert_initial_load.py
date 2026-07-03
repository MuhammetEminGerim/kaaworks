with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Revert initial body data-theme back to dark
content = content.replace('<body data-module-load="" data-load="wrapper" data-theme="light">', '<body data-module-load="" data-load="wrapper" data-theme="dark">')

# 2. Remove the Instant Light Load & Header Display Override CSS block
if "/* Instant Light Load & Header Display Override */" in content:
    idx_start = content.find("/* Instant Light Load & Header Display Override */")
    idx_end = content.find("/* Bulletproof Burgundy", idx_start)
    if idx_end == -1:
        idx_end = content.find("</style>", idx_start)
    if idx_start != -1 and idx_end != -1:
        content = content[:idx_start] + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully reverted initial load changes.")
