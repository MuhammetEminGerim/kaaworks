with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

old_logo_str = 'style="text-decoration:none; font-family:\'Syne\', sans-serif; font-weight:800; font-size:24px; color:#252525; letter-spacing:1px;"> KAA WORKS</a>'
new_logo_str = 'style="display: flex; align-items: center; text-decoration: none;"><img src="assets/kaa-logo.png" alt="KAA Works Logo" class="navbar__brand-img" style="height: 4.2rem; width: auto; object-fit: contain; display: block;" /></a>'

if old_logo_str in content:
    content = content.replace(old_logo_str, new_logo_str)

# Add responsive styling for navbar logo
logo_css = """/* Responsive Brand Logo Styling */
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
}
"""

if "Responsive Brand Logo Styling" not in content:
    idx = content.find("/* KAA Works Premium Styling Overrides")
    if idx != -1:
        content = content[:idx+len("/* KAA Works Premium Styling Overrides */\n")] + logo_css + "\n" + content[idx+len("/* KAA Works Premium Styling Overrides */\n"):]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully replaced text logo with assets/kaa-logo.png.")
