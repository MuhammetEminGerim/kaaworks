with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

idx = content.find("<style>")
if idx != -1:
    new_logo_css = """
/* Responsive Brand Logo Styling - Prominent Large Size */
.navbar__brand-img {
    height: 7.5rem !important;
    width: auto !important;
    max-height: none !important;
    object-fit: contain !important;
    transition: opacity 0.3s ease, transform 0.3s ease;
}
.header__logo:hover .navbar__brand-img {
    opacity: 0.88;
    transform: scale(1.04);
}
@media screen and (max-width: 768px) {
    .navbar__brand-img {
        height: 5.4rem !important;
    }
}
"""
    content = content[:idx+len("<style>")] + new_logo_css + content[idx+len("<style>"):]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied large logo CSS rule inside <style>.")
