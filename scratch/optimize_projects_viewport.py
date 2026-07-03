with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

target = """.projects__visual-w {
    width: 100% !important;
    height: 37rem !important;"""

replacement = """.s.is--projects {
    padding-top: 5.5rem !important;
    padding-bottom: 6rem !important;
}
.s.is--projects .section__header {
    margin-bottom: 2.2rem !important;
}
.projects__visual-w {
    width: 100% !important;
    height: 30rem !important;
    max-height: 42vh !important;"""

if target in content:
    content = content.replace(target, replacement, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated index.html projects viewport height and padding!")
