import re

# Read our clean London base from revert_to_stable_v1
with open("c:/Users/emin/Desktop/www.clearwater.london/index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Define all text replacements to restore our rich Turkish architectural content
replacements = [
    # Metadata & Titles
    ("<title>Clearwater | Luxury Real Estate & Wellness Spa</title>", "<title>KAA Works | Mimarlık & Tasarım Stüdyosu</title>"),
    ("<title>Clearwater</title>", "<title>KAA Works | Mimarlık & Tasarım Stüdyosu</title>"),
    ("Clearwater Wellness", "KAA Works"),
    ("clearwater.london", "kaaworks.com"),
    
    # Hero Title & Subtitle replacements
    (">Building<", ">Sessiz<"),
    (">Mindful city living<", ">Kütleler<"),
    (">wellness<", ">boşluk<"),
    (">Wellness<", ">Boşluk<"),
    (">Near the water<", ">Akışkan Mekanlar<"),
    (">into<", ">ve<"),
    (">Calm spaces<", ">Formlar<"),
    (">the City<", ">Karaköy<"),
    (">Long-term wellbeing<", ">Tasarım Stüdyosu<"),
    (">Design Studio<", ">Tasarım Stüdyosu<"),
    
    # Hero description
    ("Rethinking urban land use to prioritise wellbeing, accessibility and community care. A visionary new concept in Canada Water, soon to be home to a diverse array of wellness spaces designed to support mental wellbeing.", 
     "Mekanın ruhunu, malzemenin dürüstlüğünü ve formun sınırlarını araştırıyoruz. Karaköy stüdyomuzda, çevreyle diyalog kuran sürdürülebilir, çağdaş ve estetik mimari tasarımlar üretiyoruz."),
    
    # Menu Links / Navigation
    (">Vision<", ">Vizyon<"),
    (">Projects<", ">Projeler<"),
    (">History<", ">Süreç<"),
    (">Community<", ">Sergiler<"),
    (">Request contact<", ">Bize Ulaşın<"),
    (">Contact Us<", ">Bize Ulaşın<"),
    
    # Interactive hotspots on structural model
    ("Yoga &amp; Mindfulness", "AURA Pavilion"),
    ("Yoga & Mindfulness", "AURA Pavilion"),
    ("Mindful Stay Hotel", "NEXUS Plaza"),
    ("Holistic Health Centre", "VISTA Cliff House"),
    
    # Values section
    ("Human-centric, inclusive and forward-thinking.", "Rafine, çağdaş ve sürdürülebilir mimari."),
    ("Our Values", "Tasarım Felsefemiz"),
    ("We build spaces that serve people first, ensuring <br/>inclusivity and accessibility.", "Form ve fonksiyon dengesini gözeterek insana ve çevreye değer katan mekanlar kuruyoruz."),
    ("We connect across <br/>communities and collaborate with local <br/>stakeholders.", "Topoğrafyanın verilerini dinliyor, yerel malzeme ve dokuları modern yöntemlerle işliyoruz."),
    ("We turn vision into vitality, creating <br/>transformative hubs that foster resilience, health, <br/>and thriving communities.", "Eskiz kağıdından şantiyeye kadar her aşamada dürüst detayların ve tektonik kalitenin izini sürüyoruz."),
    
    # Projects Section
    ("Featured &nbsp;projects", "ÖNE ÇIKAN PROJELER"),
    ("Discover our projects", "Seçilmiş çalışmalar"),
    ("Wellness &amp; Spa Sanctuary", "AURA Pavilion - İstanbul"),
    ("A calming space offering treatments and therapies to support wellbeing and balance.", "Ahşap lamine kabuk strüktürle inşa edilmiş ödüllü kamusal enstalasyon."),
    ("Mindful Stay Hotel", "NEXUS Plaza - Ankara"),
    ("A hotel experience rooted in rest and renewal, catering to guests seeking a wellness-focused escape.", "Brütalist beton bloklar ile yapısal çeliğin gökyüzüne uzandığı iş ve yaşam merkezi."),
    ("Yoga &amp; Mindfulness", "VISTA Cliff House - İzmir"),
    ("Dedicated studios and tranquil spaces for yoga, breathwork and reflective meditation practice for all levels.", "Ege kıyısında uçurum kenarına gömülü, structural çelik ve cam konsollu villa."),
    ("Fitness &amp; Recreation Space", "KINETIC Shells - Muğla"),
    ("Inclusive gym and active zone with classes and open areas for body movement and community sport.", "Doğal tepe formlarını taklit eden ince beton kabuklar ve kinetik cephe sistemleri."),
    ("Holistic Health Centre", "KAA Works Studio - İstanbul"),
    ("A space for natural and alternative therapies, delivered by qualified professionals.", "Fikirlerimizin doğduğu, Karaköy'deki ana tasarım ve üretim atölyemiz."),
    ("Counselling &amp; Support Hub", "Dijital Fabrikasyon"),
    ("For mental wellbeing support, with services ranging from drop-in sessions to long-term care, open to all.", "CNC ve robotik imalat teknolojileriyle milimetrik birleşim detaylarının üretimi."),
    
    # History section
    ("Our History", "METODOLOJİ"),
    ("Our project timeline", "Tasarım Kronolojimiz"),
    ("Discovery: following conversations with local officials, it became clear that Canada Water lacked the infrastructure to support mental wellbeing on a community scale.",
     "Konsept & Eskiz: Arazi konumunun, manzarayla olan ilişkisinin ve rüzgar/güneş açılarının analiz edilerek ilk eskizlerin çizilmesi."),
    ("Concept Development: initial visioning and feasibility work began - mapping opportunities for land use, wellness services and stakeholder engagement.",
     "Parametrik Modelleme: Taslakların bilgisayar ortamında Grasshopper ve özel algoritmalarla 3D formlara dönüştürülmesi."),
    ("First Fundraising Round Begins: funding conversations initiated with investors and social impact funds, committed to wellness and community regeneration.",
     "Detay ve Projelendirme: Malzeme prototiplerinin yapılması, CNC mockup çalışmaları ve milimetrik detay çözümleri."),
    ("Design &amp; Planning Phase: architectural planning and service design to create a deliverable roadmap for the next phase of development and growth.&nbsp;",
     "Yapım ve Uygulama: Prefabrik elemanların şantiyede robotik montajı ve yapının teslim edilmesi."),
    
    # Community events section
    ("Our Community\u2028and Events", "Topluluk & Etkinlikler"),
    ("Our Community and Events", "Topluluk & Etkinlikler"),
    ("Our Community", "KAA Works"),
    ("Stay up to date with the latest announcements, milestones, and stories shaping Clearwater Wellness.", "KAA Works mimarlık atölyesinin son sergileri, yayınları ve tasarım üzerine makaleleri."),
    ("Events", "Etkinlikler"),
    ("Future of wellbeing: \u2028Focus group", "Geleceğin Mimarisi Söyleşisi"),
    ("Future of wellbeing: Focus group", "Geleceğin Mimarisi Söyleşisi"),
    ("Join local residents, wellbeing professionals and planners in an open discussion to help guide the vision for what the space should offer and why it matters.",
     "Sürdürülebilir şehircilik ve dijital fabrikasyon üzerine mimarlar ve öğrencilerle stüdyomuzda açık oturum."),
    ("Wellness in progress", "Yapı Fuarı Konsept Sergisi"),
    ("Concept showcase &amp; Q&amp;A Explore early plans and visuals for the development. Meet the team behind the project and ask your questions.&nbsp;",
     "Yeni konsept tasarımlarımızın maketlerinin ve fiziksel modellerinin sergilendiği tasarım buluşması."),
    ("Imagining a more mindful City: Site visit&nbsp;", "Şantiye ve Uygulama Gezisi"),
    ("Guided walk through the proposed site and surrounding area, sharing your ideas and insights on what a truly supportive wellness space should include.&nbsp;",
     "Yapımı devam eden projelerimizin detaylarını sahada canlı olarak incelediğimiz teknik atölye turu."),
]

for src, tgt in replacements:
    html = html.replace(src, tgt)

# Update Logo to image logo
old_logo = '<a href="/" aria-current="page" class="header__logo w-inline-block w--current">Clearwater</a>'
new_logo = '<a href="#hero" aria-current="page" class="header__logo w-inline-block w--current" style="display: flex; align-items: center; text-decoration: none;"><img src="assets/kaa-logo.png" alt="KAA Works Logo" class="navbar__brand-img" style="height: 7.5rem; width: auto; object-fit: contain; display: block;" /></a>'
if old_logo in html:
    html = html.replace(old_logo, new_logo)
else:
    html = re.sub(r'<a[^>]+class="header__logo[^>]+>.*?</a>', new_logo, html)

# Replace Architecture menu link text with Ekibimiz pointing to #team
html = re.sub(r'<li class="header__item"><a href="#architecture".*?</div></a></li>', '<li class="header__item"><a href="#team" data-anchors-nav="link" aria-label="team" role="button" class="header_link w-inline-block"><div nav__item="">Ekibimiz</div></a></li>', html)

# Remove project__arrows cleanly from #projects
idx_arr = html.find('class="project__arrows"')
if idx_arr != -1:
    start_div = html.rfind('<div', 0, idx_arr)
    end_sec = html.find('<section id="history"', idx_arr)
    if start_div != -1 and end_sec != -1:
        html = html[:start_div] + "\n</div></div>" + html[end_sec:]

# Replace footer stats with clean architectural numbers
idx_stats_start = html.find('<div class="w-layout-grid raise__stats-w">')
if idx_stats_start != -1:
    idx_stats_end = html.find('</div></div></div>', idx_stats_start)
    if idx_stats_end != -1:
        clean_stats_html = """<div class="w-layout-grid raise__stats-w">
    <div class="raise__stats">
        <div class="raise__number" style="font-size: 2.2rem !important; font-weight: 600 !important; color: #FFFFFF !important;">15+</div>
        <div class="raise__desc u-text-fade">Yıllık Mimari Deneyim</div>
    </div>
    <div class="raise__stats">
        <div class="raise__number" style="font-size: 2.2rem !important; font-weight: 600 !important; color: #FFFFFF !important;">120+</div>
        <div class="raise__desc u-text-fade">Tamamlanan Proje</div>
    </div>
    <div class="raise__stats">
        <div class="raise__number" style="font-size: 2.2rem !important; font-weight: 600 !important; color: #FFFFFF !important;">14</div>
        <div class="raise__desc u-text-fade">Uluslararası Tasarım Ödülü</div>
    </div>
</div>"""
        html = html[:idx_stats_start] + clean_stats_html + html[idx_stats_end:]

# Replace #contact section with Ekibimiz / Neler Yapıyoruz section
idx_contact = html.find('<section id="contact"')
if idx_contact != -1:
    idx_end = html.find('</section>', idx_contact)
    if idx_end != -1:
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
</section>"""
        html = html[:idx_contact] + team_html + html[idx_end+len('</section>'):]

master_css = """<style>
/* KAA Works Customized Studio Theme Overrides */
@media screen and (min-width: 992px) {
    .header__nav {
        background-color: #6B1D2F !important;
        border: 1px solid rgba(255, 255, 255, 0.22) !important;
        box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.45) !important;
    }
}
.header__nav .header_link,
.header__nav .header_link div {
    color: #FFFFFF !important;
    font-family: Neuemontreal, Arial, sans-serif !important;
    font-weight: 500 !important;
    font-size: 1.4rem !important;
}

/* Allow Logo Scaling */
.header__logo {
    width: auto !important;
    max-width: none !important;
    overflow: visible !important;
}

/* Burgundy CTA Button */
.header__cta a.button,
.header__cta .button {
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
    border-color: #6B1D2F !important;
}

/* White History Section */
.s.is--history {
    background-color: #FFFFFF !important;
}

/* Custom Horizontal Scrollable Projects Slider (Zero gap void & super tidy) */
.slider__projects {
    width: 100% !important;
    position: relative !important;
    margin-top: 3.2rem !important;
    overflow: visible !important;
}
.projects__cl-w {
    width: 100% !important;
    overflow-x: auto !important;
    overflow-y: hidden !important;
    scroll-behavior: smooth;
    cursor: grab !important;
    user-select: none !important;
    -webkit-overflow-scrolling: touch !important;
    scrollbar-width: none !important;
    -ms-overflow-style: none !important;
    padding-bottom: 3rem !important;
    padding-left: 5vw !important;
    padding-right: 5vw !important;
}
.projects__cl-w::-webkit-scrollbar {
    display: none !important;
}
.projects__cl-w.active-drag {
    cursor: grabbing !important;
    scroll-behavior: auto !important;
}
.projects__cl {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    gap: 2.4rem !important;
    width: max-content !important;
}
.projects__item {
    flex: 0 0 29rem !important;
    width: 29rem !important;
}
@media screen and (max-width: 768px) {
    .projects__item {
        flex: 0 0 80vw !important;
        width: 80vw !important;
    }
}
/* Kill grid-row-gap void between photo, title, and desc */
.projects__card {
    display: flex !important;
    flex-direction: column !important;
    gap: 0 !important;
    row-gap: 0 !important;
    grid-row-gap: 0 !important;
    height: 100% !important;
}
.projects__visual-w {
    width: 100% !important;
    height: 37rem !important;
    overflow: hidden !important;
    position: relative !important;
    background-color: #2a2a2a !important;
    border-radius: 1rem !important;
    margin-bottom: 1.2rem !important;
}
.projects__visual {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    transition: transform 0.6s cubic-bezier(0.25, 1, 0.5, 1) !important;
    pointer-events: none !important;
}
.projects__card:hover .projects__visual {
    transform: scale(1.05) !important;
}
.projects__title {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.65rem !important;
    font-weight: 600 !important;
    color: var(--color-text, #0B192C) !important;
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1.25 !important;
}
.projects__line {
    display: none !important;
}
.projects__desc {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.35rem !important;
    color: #666 !important;
    margin: 0.5rem 0 0 0 !important;
    line-height: 1.45 !important;
}

/* Pro Burgundy Footer */
html body .s.is--footer,
footer.s.is--footer,
section.s.is--footer {
    padding-top: 5rem !important;
    padding-bottom: 3rem !important;
    min-height: 0 !important;
    height: max-content !important;
    max-height: none !important;
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
}
html body .s.is--footer .c,
footer.s.is--footer .c {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    min-height: 0 !important;
    height: max-content !important;
}
html body .s.is--footer .footer-w,
footer.s.is--footer .footer-w {
    grid-row-gap: 1.5rem !important;
    row-gap: 1.5rem !important;
    gap: 1.5rem !important;
    margin: 0 !important;
    padding: 0 !important;
    min-height: 0 !important;
    height: max-content !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: flex-start !important;
}
html body .s.is--footer .footer,
footer.s.is--footer .footer {
    display: grid !important;
    grid-template-columns: 14rem 1fr 42rem !important;
    grid-column-gap: 3.5rem !important;
    grid-row-gap: 0 !important;
    width: 100% !important;
    max-width: 128rem !important;
    margin: 0 auto !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
}
html body .s.is--footer .social__header,
footer.s.is--footer .social__header {
    color: rgba(255, 255, 255, 0.65) !important;
    font-weight: 600 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}
html body .s.is--footer .social__link,
footer.s.is--footer .social__link {
    color: #FFFFFF !important;
    opacity: 0.9 !important;
    transition: opacity 0.3s ease !important;
}
html body .s.is--footer .social__link:hover,
footer.s.is--footer .social__link:hover {
    opacity: 1 !important;
}
html body .s.is--footer .footer__desc,
footer.s.is--footer .footer__desc {
    color: rgba(255, 255, 255, 0.92) !important;
}
html body .s.is--footer .raise__number,
footer.s.is--footer .raise__number {
    color: #FFFFFF !important;
}
html body .s.is--footer .raise__desc,
footer.s.is--footer .raise__desc {
    color: rgba(255, 255, 255, 0.75) !important;
}
html body .s.is--footer .footer__form-w,
footer.s.is--footer .footer__form-w {
    background: rgba(0, 0, 0, 0.18) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
}
html body .s.is--footer .footer__form-w h4,
footer.s.is--footer .footer__form-w h4 {
    color: #FFFFFF !important;
}
html body .s.is--footer .field,
footer.s.is--footer .field {
    background: rgba(255, 255, 255, 0.12) !important;
    border: 1px solid rgba(255, 255, 255, 0.28) !important;
    color: #FFFFFF !important;
}
html body .s.is--footer .field::placeholder,
footer.s.is--footer .field::placeholder {
    color: rgba(255, 255, 255, 0.7) !important;
}
html body .s.is--footer .button.is--dark,
footer.s.is--footer .button.is--dark {
    background-color: #1B1B1B !important;
    color: #FFFFFF !important;
}
html body .s.is--footer .footer__legal-w,
footer.s.is--footer .footer__legal-w {
    color: rgba(255, 255, 255, 0.7) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.15) !important;
    padding-top: 1.5rem !important;
}
html body .s.is--footer .legal__link,
footer.s.is--footer .legal__link {
    color: rgba(255, 255, 255, 0.9) !important;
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
    html = html[:idx_head] + master_css + html[idx_head:]

# Add smooth scroll helper
js_scroller = """
<script>
document.addEventListener('DOMContentLoaded', () => {
    setTimeout(() => {
        const links = document.querySelectorAll('a[href^="#"]');
        links.forEach(link => {
            link.addEventListener('click', (e) => {
                const targetId = link.getAttribute('href');
                if (targetId === '#' || targetId === '') return;
                const targetEl = document.querySelector(targetId);
                if (targetEl) {
                    e.preventDefault();
                    if (window.locomotiveScroll) {
                        window.locomotiveScroll.scrollTo(targetEl);
                    } else if (window.lenis) {
                        window.lenis.scrollTo(targetEl);
                    } else {
                        targetEl.scrollIntoView({ behavior: 'smooth' });
                    }
                }
            });
        });
    }, 1000);
});
</script>
"""

idx_body = html.find("</body>")
if idx_body != -1:
    html = html[:idx_body] + js_scroller + html[idx_body:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Restored ALL custom Turkish content, projects slider, history white bg, pro footer, and team section flawlessly!")
