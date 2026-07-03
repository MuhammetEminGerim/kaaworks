with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove the extreme 10rem padding rule
old_extreme_css = """/* Prevent section headers from getting hidden under fixed navbar when menu items are clicked */
.s.is--projects .section__header,
.s.is--values .values__header-w,
.s.is--history .section__header,
.s.is--community .section__header,
.s.is--projects .c.is--full {
    padding-top: 10rem !important;
}
.s.is--projects,
.s.is--values,
.s.is--history,
.s.is--community {
    padding-top: 4rem !important;
}"""

# Balanced natural spacing (just 3.5rem so it clears navbar cleanly without empty gap)
natural_css = """/* Natural balanced spacing clearing navbar without huge gaps */
html, body, #main {
    scroll-padding-top: 12rem !important;
}
.s.is--projects .section__header,
.s.is--values .values__header-w,
.s.is--history .section__header,
.s.is--community .section__header {
    margin-top: 3.5rem !important;
}"""

if old_extreme_css in content:
    content = content.replace(old_extreme_css, natural_css)
elif "Prevent section headers from getting hidden" in content:
    idx = content.find("/* Prevent section headers from getting hidden")
    idx_end = content.find("/* Header CTA Button Styling", idx)
    if idx != -1 and idx_end != -1:
        content = content[:idx] + natural_css + "\n" + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Replaced extreme 10rem padding with natural balanced 3.5rem spacing.")
