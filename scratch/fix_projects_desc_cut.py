with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

card_fix_css = """/* Ensure project descriptions and cards never get clipped or cut off at bottom */
.projects__cl-w.swiper,
.slider__projects,
.projects__cl,
.projects__item,
.projects__card {
    overflow: visible !important;
    height: auto !important;
}
.projects__cl-w.swiper {
    padding-bottom: 4rem !important;
}
.s.is--projects {
    padding-bottom: 16rem !important;
}
.projects__desc {
    opacity: 1 !important;
    visibility: visible !important;
    display: block !important;
}"""

if "Ensure project descriptions and cards never get clipped" not in content:
    idx = content.find("/* Exact 8.5rem top clearance")
    if idx != -1:
        content = content[:idx] + card_fix_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied card visibility and bottom clearance override.")
