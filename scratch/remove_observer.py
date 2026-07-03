with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove the dangerous MutationObserver script
start_tag = "<script>\n// Force indicator to match bordo navbar"
end_tag = "})();\n</script>"

if start_tag in content and end_tag in content:
    start_idx = content.find(start_tag)
    end_idx = content.find(end_tag) + len(end_tag)
    content = content[:start_idx] + content[end_idx:]
    print("Removed MutationObserver script successfully.")
else:
    import re
    content = re.sub(r'<script>\s*// Force indicator to match bordo navbar.*?</script>', '', content, flags=re.DOTALL)
    print("Removed via regex.")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
