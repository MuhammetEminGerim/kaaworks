with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove HTML
start_html = content.find("<!-- Wide Studio Workspace Showcase -->")
if start_html != -1:
    end_html = content.find("<!-- Minimalist Quote Block -->", start_html)
    if end_html != -1:
        content = content[:start_html] + content[end_html:]

# 2. Remove CSS
start_css = content.find("/* Wide Studio Workspace Row Below Grid */")
if start_css != -1:
    end_css = content.find("/* Minimalist Quote Footer */", start_css)
    if end_css != -1:
        content = content[:start_css] + content[end_css:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully removed the wide studio workspace photo section!")
