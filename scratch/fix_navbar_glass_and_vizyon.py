with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Translate Vizyon copy
if "Our Vizyon" in content:
    content = content.replace("Our Vizyon", "Vizyonumuz")

old_viz_eng = "We turn vision ve vitality, creating <br/>transformative hubs that foster resilience, health, <br/>and thriving communities."
new_viz_tr = "Mimarinin geleceğini estetik ve sürdürülebilirlikle şekillendiriyor; <br/>sağlıklı, dayanıklı ve zengin toplumsal bağlar kuran <br/>yaşam merkezleri tasarlıyoruz."

if old_viz_eng in content:
    content = content.replace(old_viz_eng, new_viz_tr)

# 2. Update Header Navbar Styling to Frosted Glassmorphism & Add Scroll Margin
old_navbar_css = """@media screen and (min-width: 992px) {
    .header__nav {
        background-color: #6B1D2F !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.35) !important;
    }
}"""

new_navbar_css = """@media screen and (min-width: 992px) {
    .header__nav {
        background-color: rgba(107, 29, 47, 0.42) !important;
        -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
        backdrop-filter: blur(20px) saturate(180%) !important;
        border: 1px solid rgba(255, 255, 255, 0.25) !important;
        box-shadow: 0 0.8rem 3.2rem rgba(0, 0, 0, 0.2) !important;
        transition: background-color 0.4s ease, box-shadow 0.4s ease, border-color 0.4s ease !important;
    }
    .header__nav:hover {
        background-color: rgba(107, 29, 47, 0.85) !important;
        border-color: rgba(255, 255, 255, 0.45) !important;
        box-shadow: 0 1rem 3.6rem rgba(107, 29, 47, 0.4) !important;
    }
}

/* Prevent fixed header from overlapping anchor destinations */
#values, #projects, #contact, .s.is--values {
    scroll-margin-top: 14rem !important;
}
.values__header-w {
    padding-top: 4rem !important;
}
"""

if old_navbar_css in content:
    content = content.replace(old_navbar_css, new_navbar_css)
elif "Header Navbar Capsule" in content:
    # Replace whole style block if needed
    idx = content.find("/* Header Navbar Capsule")
    idx_end = content.find(".header__nav .header_link,", idx)
    if idx != -1 and idx_end != -1:
        content = content[:idx] + "/* Header Navbar Capsule - Frosted Glassmorphism */\n" + new_navbar_css + "\n" + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied Frosted Glassmorphism navbar, scroll margins, and Vizyon translations.")
