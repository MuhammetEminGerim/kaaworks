import os, re

# 1. Read original clean base from www.clearwater.london
base_path = "c:/Users/emin/Desktop/www.clearwater.london/index.html"
with open(base_path, "r", encoding="utf-8") as f:
    html = f.read()

# Also read current index.html to extract our clean Projects and Team sections
with open("index.html", "r", encoding="utf-8") as f:
    current_html = f.read()

# Extract #projects section from current_html
idx_proj = current_html.find('<section id="projects"')
idx_proj_end = current_html.find('<section id="history"', idx_proj)
if idx_proj != -1 and idx_proj_end != -1:
    projects_section = current_html[idx_proj:idx_proj_end]
else:
    projects_section = None

# Extract #team section from current_html
idx_team = current_html.find('<section id="team"')
idx_team_end = current_html.find('<footer', idx_team)
if idx_team != -1 and idx_team_end != -1:
    team_section = current_html[idx_team:idx_team_end]
else:
    team_section = None

# 2. Update Title and Metadata
html = html.replace("<title>Clearwater | Luxury Real Estate & Wellness Spa</title>", "<title>KAA Works | Mimarlık & Tasarım Stüdyosu</title>")
html = html.replace("<title>Clearwater</title>", "<title>KAA Works | Mimarlık & Tasarım Stüdyosu</title>")

# 3. Update Header Logo
old_logo = '<a href="/" aria-current="page" class="header__logo w-inline-block w--current">Clearwater</a>'
new_logo = '<a href="#hero" aria-current="page" class="header__logo w-inline-block w--current" style="display: flex; align-items: center; text-decoration: none;"><img src="assets/kaa-logo.png" alt="KAA Works Logo" class="navbar__brand-img" style="height: 7.5rem; width: auto; object-fit: contain; display: block;" /></a>'
if old_logo in html:
    html = html.replace(old_logo, new_logo)
else:
    # Regex fallback for header__logo
    html = re.sub(r'<a[^>]+class="header__logo[^>]+>.*?</a>', new_logo, html)

# 4. Update Header Nav Items
html = html.replace('>Vision<', '>Vizyon<')
html = html.replace('href="#values"', 'href="#values"')
html = html.replace('>Projects<', '>Projeler<')
html = html.replace('>History<', '>Süreç<')
html = html.replace('>Community<', '>Sergiler<')

# Replace Architecture link with Ekibimiz link
old_arch_link = '<li class="header__item"><a href="#architecture" data-anchors-nav="link" aria-label="architecture" role="button" class="header_link w-inline-block"><div nav__item="">Architecture</div></a></li>'
new_team_link = '<li class="header__item"><a href="#team" data-anchors-nav="link" aria-label="team" role="button" class="header_link w-inline-block"><div nav__item="">Ekibimiz</div></a></li>'
if old_arch_link in html:
    html = html.replace(old_arch_link, new_team_link)
else:
    html = re.sub(r'<li class="header__item"><a href="#architecture".*?</li>', new_team_link, html)

# Update CTA button
html = html.replace('>Request contact<', '>Bize Ulaşın<')
html = html.replace('href="#contact"', 'href="#contact"')

# 5. Update Hero Floating Words
html = html.replace('>Quiet<', '>Sessiz<')
html = html.replace('>Masses<', '>Kütleler<')
html = html.replace('>void<', '>boşluk<')
html = html.replace('>Fluid Spaces<', '>Akışkan Mekanlar<')
html = html.replace('>and<', '>ve<')
html = html.replace('>Forms<', '>Formlar<')
html = html.replace('>Clearwater<', '>Karaköy<')
html = html.replace('>Design Studio<', '>Tasarım Stüdyosu<')
html = html.replace('>Wellness Spa<', '>Tasarım Stüdyosu<')

# 6. Replace #projects section if extracted
if projects_section:
    old_proj_start = html.find('<section id="projects"')
    old_proj_end = html.find('<section id="history"', old_proj_start)
    if old_proj_start != -1 and old_proj_end != -1:
        html = html[:old_proj_start] + projects_section + html[old_proj_end:]

# 7. Replace #architecture section with #team section if extracted
if team_section:
    old_arch_start = html.find('<section id="architecture"')
    old_arch_end = html.find('<footer', old_arch_start)
    if old_arch_start != -1 and old_arch_end != -1:
        html = html[:old_arch_start] + team_section + html[old_arch_end:]

# 8. Clean CSS overrides to ensure Burgundy navbar, logo scaling, and burgundy footer WITHOUT breaking GSAP
clean_custom_css = """<style>
/* KAA Works Clean Architecture Theme Overrides */
@media screen and (min-width: 992px) {
    .header__nav {
        background-color: #6B1D2F !important;
        border: 1px solid rgba(255, 255, 255, 0.22) !important;
        box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.45) !important;
        -webkit-backdrop-filter: none !important;
        backdrop-filter: none !important;
    }
}
.header__nav .header_link,
.header__nav .header_link div {
    color: #FFFFFF !important;
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-weight: 500 !important;
    font-size: 1.4rem !important;
}
.header__indicator {
    background-color: rgba(0, 0, 0, 0.35) !important;
    border-radius: 4rem !important;
}

/* Allow Logo Scaling */
.header__logo {
    width: auto !important;
    max-width: none !important;
    overflow: visible !important;
}
@media screen and (max-width: 768px) {
    .navbar__brand-img {
        height: 5.4rem !important;
    }
}

/* Burgundy CTA Button */
.header__cta a.button,
.header__cta .button {
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
    border-color: #6B1D2F !important;
}
.header__cta a.button:hover {
    background-color: #541624 !important;
}

/* Burgundy Footer */
footer.s.is--footer,
section.s.is--footer {
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
}
footer.s.is--footer .c {
    background-color: transparent !important;
}
</style>
"""

# Insert custom CSS inside <head> right before </head>
idx_head = html.find("</head>")
if idx_head != -1:
    html = html[:idx_head] + clean_custom_css + html[idx_head:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Successfully restored from clean www.clearwater.london base while keeping KAA Works content and animations intact.")
