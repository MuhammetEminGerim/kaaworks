with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

exact_css = """/* Exact 8.5rem top clearance so titles sit right below navbar without huge empty gaps */
.s.is--projects,
.s.is--values,
.s.is--history,
.s.is--community {
    padding-top: 8.5rem !important;
}
.s.is--projects .section__header,
.s.is--values .values__header-w,
.s.is--history .section__header,
.s.is--community .section__header,
.s.is--projects .c.is--full {
    padding-top: 0 !important;
    margin-top: 0 !important;
}"""

idx = content.find("/* Natural balanced spacing")
idx_end = content.find("/* Header CTA Button Styling", idx)
if idx != -1 and idx_end != -1:
    content = content[:idx] + exact_css + "\n" + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied exact 8.5rem clearance padding.")
