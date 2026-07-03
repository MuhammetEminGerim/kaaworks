with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

hero_layout_css = """/* Rock-Solid Hero Typography Composition (Prevents left-collapse & jumping) */
.hero__intro-w {
    width: 100% !important;
    max-width: 130rem !important;
    margin: 8rem auto 0 auto !important;
    padding-left: 4% !important;
    padding-right: 4% !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: flex-start !important;
}
.hero__title-w {
    display: inline-flex !important;
    position: relative !important;
    transition: margin-left 0.3s ease !important;
}
.hero__title-w._01 { margin-left: 20% !important; }
.hero__title-w._02 { margin-left: 5% !important; }
.hero__title-w._03 { margin-left: 38% !important; }
.hero__title-w._04 { margin-left: 48% !important; }

@media screen and (max-width: 992px) {
    .hero__title-w._01 { margin-left: 10% !important; }
    .hero__title-w._02 { margin-left: 0% !important; }
    .hero__title-w._03 { margin-left: 20% !important; }
    .hero__title-w._04 { margin-left: 30% !important; }
}
"""

if "Rock-Solid Hero Typography" not in content:
    idx = content.find("/* Prevent overscroll bar under footer */")
    if idx != -1:
        content = content[:idx] + hero_layout_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Added rock-solid hero typography layout composition.")
