with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

section_spacing_css = """/* Prevent section headers from getting hidden under fixed navbar when menu items are clicked */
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
}
"""

if "Prevent section headers from getting hidden" not in content:
    idx = content.find("/* Header CTA Button Styling")
    if idx != -1:
        content = content[:idx] + section_spacing_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Added top padding for all menu anchor destinations so titles never hide under navbar.")
