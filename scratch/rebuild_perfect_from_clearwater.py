import re

# 1. Read clean base from London template
with open("c:/Users/emin/Desktop/www.clearwater.london/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Also read current index.html to extract our clean Projects cards if needed, or let's build them cleanly
# Let's extract projects cards from scratch/modify_site_final.py or scratch/update_team_grid.py if available, or let's check current_html
# Actually let's check what projects_html we have or keep original projects structure with our text

# Update Title
html = html.replace("<title>Clearwater | Luxury Real Estate & Wellness Spa</title>", "<title>KAA Works | Mimarlık & Tasarım Stüdyosu</title>")
html = html.replace("<title>Clearwater</title>", "<title>KAA Works | Mimarlık & Tasarım Stüdyosu</title>")

# Update Logo
old_logo = '<a href="/" aria-current="page" class="header__logo w-inline-block w--current">Clearwater</a>'
new_logo = '<a href="#hero" aria-current="page" class="header__logo w-inline-block w--current" style="display: flex; align-items: center; text-decoration: none;"><img src="assets/kaa-logo.png" alt="KAA Works Logo" class="navbar__brand-img" style="height: 7.5rem; width: auto; object-fit: contain; display: block;" /></a>'
if old_logo in html:
    html = html.replace(old_logo, new_logo)
else:
    html = re.sub(r'<a[^>]+class="header__logo[^>]+>.*?</a>', new_logo, html)

# Update Menu Items
html = html.replace('>Vision<', '>Vizyon<')
html = html.replace('>Projects<', '>Projeler<')
html = html.replace('>History<', '>Süreç<')
html = html.replace('>Community<', '>Sergiler<')

# Replace Architecture link with Ekibimiz link pointing to #team
html = re.sub(r'<li class="header__item"><a href="#architecture".*?</div></a></li>', '<li class="header__item"><a href="#team" data-anchors-nav="link" aria-label="team" role="button" class="header_link w-inline-block"><div nav__item="">Ekibimiz</div></a></li>', html)

# Update CTA
html = html.replace('>Request contact<', '>Bize Ulaşın<')

# Update Hero Words
html = html.replace('>Quiet<', '>Sessiz<')
html = html.replace('>Masses<', '>Kütleler<')
html = html.replace('>void<', '>boşluk<')
html = html.replace('>Fluid Spaces<', '>Akışkan Mekanlar<')
html = html.replace('>and<', '>ve<')
html = html.replace('>Forms<', '>Formlar<')
html = html.replace('>Clearwater<', '>Karaköy<')
html = html.replace('>Design Studio<', '>Tasarım Stüdyosu<')
html = html.replace('>Wellness Spa<', '>Tasarım Stüdyosu<')

# Replace <section class="s is--architecture"> up to <section id="valuesSticky" with Ekibimiz / Studio section
idx_arch = html.find('<section class="s is--architecture">')
idx_next = html.find('<section id="valuesSticky"', idx_arch)
if idx_arch != -1 and idx_next != -1:
    team_html = """<section id="team" class="s is--team">
    <div class="c">
        <!-- Split Header Layout -->
        <div class="team__header-split">
            <h2 class="team__main-title u-text-h2">KAA Works'te<br/>Neler Yapıyoruz?</h2>
            <div class="team__header-right">
                <p class="team__main-desc paragraph-l">KAA Works olarak Karaköy'deki stüdyomuzda mimari tasarım, iç mekan kurgusu ve kentsel peyzajı; zanaat, kolektif akıl, kalıcı etki ve zamansız estetik odağıyla harmanlıyoruz.</p>
                <div class="team__badge">Stüdyomuzla Tanışın</div>
            </div>
        </div>
        
        <!-- Asymmetric Studio & Founders Grid -->
        <div class="team__asym-grid">
            <!-- Founder 1 -->
            <div class="team__person-card">
                <div class="team__icon-burst">✦</div>
                <div class="team__portrait-w">
                    <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Kerem Ali Akbaş" class="team__portrait" loading="lazy" />
                </div>
                <h3 class="team__person-name">Kerem Ali Akbaş</h3>
                <div class="team__person-role">Yüksek Mimar, Kurucu Ortak</div>
            </div>
            
            <!-- Founder 2 -->
            <div class="team__person-card">
                <div class="team__icon-burst">✦</div>
                <div class="team__portrait-w">
                    <img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Zeynep Selin Erdem" class="team__portrait" loading="lazy" />
                </div>
                <h3 class="team__person-name">Zeynep Selin Erdem</h3>
                <div class="team__person-role">Yüksek Mimar, Kurucu Ortak</div>
            </div>
            
            <!-- Studio Workspace Photo (Wide) -->
            <div class="team__studio-card">
                <div class="team__studio-img-w">
                    <img src="https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&amp;fit=crop&amp;w=1200&amp;q=80" alt="KAA Works Karaköy Stüdyo" class="team__studio-img" loading="lazy" />
                </div>
            </div>
        </div>
        
        <!-- Manifesto Quote Block -->
        <div class="team__quote-w">
            <div class="team__quote-icon">“</div>
            <p class="team__quote-text">Sessiz boşlukların insan zihninde yarattığı dinginliği yapısal malzemeyle buluşturmak, sadece bir bina inşa etmek değil; yaşamsal bir sığınak kurmaktır.</p>
        </div>
    </div>
</section>
"""
    html = html[:idx_arch] + team_html + html[idx_next:]

# Clean CSS rules inside <head>
clean_css = """<style>
/* KAA Works Studio Theme Overrides */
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

/* Team Section Styling */
.s.is--team {
    padding: 12rem 0;
    background-color: #FAF5F5;
    color: #1A1A1A;
    overflow: hidden;
}
.team__header-split {
    display: grid;
    grid-template-columns: 1.1fr 0.9fr;
    gap: 6rem;
    align-items: start;
    margin-bottom: 8rem;
    padding-bottom: 5rem;
    border-bottom: 1px solid rgba(0,0,0,0.1);
}
.team__main-title {
    font-size: 5.2rem;
    line-height: 1.08;
    font-weight: 500;
    letter-spacing: -0.02em;
    color: #1A1A1A;
}
.team__main-desc {
    color: #4A4A4A;
    line-height: 1.6;
    margin-bottom: 2.5rem;
}
.team__badge {
    display: inline-block;
    padding: 0.8rem 1.8rem;
    border: 1px solid #6B1D2F;
    border-radius: 3rem;
    font-size: 1.3rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #6B1D2F;
}
.team__asym-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
    margin-bottom: 8rem;
}
.team__person-card {
    background: #FFFFFF;
    border-radius: 1.6rem;
    padding: 3rem;
    position: relative;
    border: 1px solid rgba(0,0,0,0.06);
    box-shadow: 0 1.5rem 4rem rgba(0,0,0,0.03);
    transition: transform 0.4s ease, box-shadow 0.4s ease;
}
.team__person-card:hover {
    transform: translateY(-0.8rem);
    box-shadow: 0 2.5rem 6rem rgba(107, 29, 47, 0.08);
}
.team__icon-burst {
    position: absolute;
    top: 2.5rem;
    right: 3rem;
    font-size: 2.2rem;
    color: #6B1D2F;
}
.team__portrait-w {
    width: 100%;
    height: 42rem;
    border-radius: 1.2rem;
    overflow: hidden;
    margin-bottom: 2.4rem;
    background: #EFEAE8;
}
.team__portrait {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.7s ease;
}
.team__person-card:hover .team__portrait {
    transform: scale(1.04);
}
.team__person-name {
    font-size: 2.4rem;
    font-weight: 500;
    margin-bottom: 0.6rem;
    color: #1A1A1A;
}
.team__person-role {
    font-size: 1.5rem;
    color: #6B1D2F;
    font-weight: 500;
}
.team__studio-card {
    grid-column: 1 / -1;
    border-radius: 1.6rem;
    overflow: hidden;
    height: 52rem;
    position: relative;
    box-shadow: 0 2rem 5rem rgba(0,0,0,0.06);
}
.team__studio-img-w {
    width: 100%;
    height: 100%;
}
.team__studio-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}
.team__quote-w {
    background: #6B1D2F;
    color: #FFFFFF;
    border-radius: 2rem;
    padding: 6rem 8rem;
    display: flex;
    align-items: center;
    gap: 4rem;
}
.team__quote-icon {
    font-size: 8rem;
    line-height: 0.8;
    font-family: Georgia, serif;
    opacity: 0.4;
}
.team__quote-text {
    font-size: 2.4rem;
    line-height: 1.5;
    font-weight: 400;
}
@media screen and (max-width: 992px) {
    .team__header-split {
        grid-template-columns: 1fr;
        gap: 3rem;
    }
    .team__asym-grid {
        grid-template-columns: 1fr;
    }
    .team__quote-w {
        padding: 4rem;
        flex-direction: column;
        align-items: flex-start;
        gap: 2rem;
    }
}
</style>
"""

idx_head = html.find("</head>")
if idx_head != -1:
    html = html[:idx_head] + clean_css + html[idx_head:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Successfully and cleanly rebuilt index.html without deleting any trailing sections.")
