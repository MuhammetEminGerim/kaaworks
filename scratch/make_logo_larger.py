with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace inline style height on logo img
content = content.replace('style="height: 4.2rem; width: auto; object-fit: contain; display: block;"', 'style="height: 7.5rem; width: auto; object-fit: contain; display: block;"')

# Update responsive CSS for navbar__brand-img
old_logo_css = """/* Responsive Brand Logo Styling */
.navbar__brand-img {
    height: 4.2rem !important;
    width: auto !important;
    object-fit: contain !important;
    transition: opacity 0.3s ease;
}
.header__logo:hover .navbar__brand-img {
    opacity: 0.85;
}
@media screen and (max-width: 768px) {
    .navbar__brand-img {
        height: 3.4rem !important;
    }
}"""

new_logo_css = """/* Responsive Brand Logo Styling */
.navbar__brand-img {
    height: 7.5rem !important;
    width: auto !important;
    max-height: none !important;
    object-fit: contain !important;
    transition: opacity 0.3s ease, transform 0.3s ease;
}
.header__logo:hover .navbar__brand-img {
    opacity: 0.85;
    transform: scale(1.04);
}
@media screen and (max-width: 768px) {
    .navbar__brand-img {
        height: 5.4rem !important;
    }
}"""

if old_logo_css in content:
    content = content.replace(old_logo_css, new_logo_css)
else:
    # If slight spacing difference, do targeted string replace
    idx = content.find(".navbar__brand-img {")
    if idx != -1:
        idx_end = content.find("/*", idx + 20)
        if idx_end != -1:
            content = content[:idx-len("/* Responsive Brand Logo Styling */\n")] + new_logo_css + "\n" + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated logo height to 7.5rem (and 5.4rem on mobile).")
