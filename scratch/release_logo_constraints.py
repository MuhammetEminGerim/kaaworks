with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove any old brand logo CSS inside style blocks
idx_old = content.find("/* Responsive Brand Logo Styling")
if idx_old != -1:
    idx_end = content.find("/*", idx_old + 10)
    if idx_end != -1:
        content = content[:idx_old] + content[idx_end:]

# Insert the complete unconstrained logo sizing rules inside <style>
unconstrained_logo_css = """/* Release parent .header__logo box constraints so KAA logo displays prominently */
.header__logo {
    width: auto !important;
    height: auto !important;
    min-width: 16rem !important;
    overflow: visible !important;
    display: flex !important;
    align-items: center !important;
}
.navbar__brand-img {
    height: 7.5rem !important;
    width: auto !important;
    max-height: none !important;
    object-fit: contain !important;
    display: block !important;
    transition: opacity 0.3s ease, transform 0.3s ease;
}
.header__logo:hover .navbar__brand-img {
    opacity: 0.88;
    transform: scale(1.04);
}
@media screen and (max-width: 768px) {
    .header__logo {
        min-width: 12rem !important;
    }
    .navbar__brand-img {
        height: 5.5rem !important;
    }
}
"""

idx_style = content.find("<style>")
if idx_style != -1:
    content = content[:idx_style+len("<style>")] + "\n" + unconstrained_logo_css + content[idx_style+len("<style>"):]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully released .header__logo width/overflow constraints and scaled logo up.")
