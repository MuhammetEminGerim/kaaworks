with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace English text
old_eng = "Rethinking urban land use to prioritise wellbeing, accessibility and community care. A visionary new concept in Canada Water, soon to be home to a diverse array of boşluk spaces designed to support mental wellbeing."
new_tr = "Mekanın ve boşluğun felsefesini, insan odaklı estetik ve toplumsal aidiyetle yeniden tasarlıyoruz. Karaköy stüdyomuzda, ışık, oran ve malzemenin harmonisiyle zihinsel ve ruhsal dinginlik sunan zamansız mimari projeler üretiyoruz."

if old_eng in content:
    content = content.replace(old_eng, new_tr)
    print("Replaced English text with Turkish copy.")
else:
    print("English text already replaced or not exact match.")

hero_sub_css = """/* Hero Subtitles & Description Precision Alignment */
.hero__title-w {
    display: inline-flex !important;
    align-items: flex-start !important;
    position: relative !important;
}
.hero__title-w .hero__subtitle,
.hero__subtitle._01,
.hero__subtitle._02,
.hero__subtitle._03 {
    margin: 1.2rem 0 0 1.8rem !important;
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-size: 1.5rem !important;
    font-weight: 500 !important;
    color: #6B1D2F !important;
    letter-spacing: 0.04em !important;
    position: relative !important;
    top: 0 !important;
    left: 0 !important;
}
.hero__desc {
    position: absolute !important;
    left: 110% !important;
    top: 10% !important;
    width: 38rem !important;
    max-width: 45vw !important;
    margin: 0 !important;
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-size: 1.5rem !important;
    line-height: 1.6 !important;
    color: #3b3b3b !important;
}

@media screen and (max-width: 992px) {
    .hero__desc {
        position: relative !important;
        left: 0 !important;
        top: 0 !important;
        width: 100% !important;
        max-width: none !important;
        margin-top: 2rem !important;
    }
}
"""

if "Hero Subtitles & Description Precision" not in content:
    idx = content.find("/* Rock-Solid Hero Typography")
    if idx != -1:
        content = content[:idx] + hero_sub_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated hero typography alignment and Turkish copy.")
