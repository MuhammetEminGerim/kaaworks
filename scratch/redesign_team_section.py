with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

new_css = """/* World-Class Architectural Team & Collective Showcase */
.s.is--team {
    padding: 10rem 0 12rem 0 !important;
    background-color: #FFFFFF !important;
    color: #0B192C !important;
    position: relative !important;
    overflow: hidden !important;
}
.team-showcase__header {
    margin-bottom: 7rem !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: flex-start !important;
    border-bottom: 1px solid rgba(11, 25, 44, 0.12) !important;
    padding-bottom: 4.5rem !important;
}
.team-showcase__subtitle {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.25rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.18em !important;
    text-transform: uppercase !important;
    color: #6B1D2F !important;
    margin-bottom: 1.6rem !important;
    display: flex !important;
    align-items: center !important;
    gap: 1.2rem !important;
}
.team-showcase__subtitle::before {
    content: "" !important;
    display: inline-block !important;
    width: 2.8rem !important;
    height: 1.5px !important;
    background-color: #6B1D2F !important;
}
.team-showcase__title {
    font-family: Ryhmesdisplay, Arial, sans-serif !important;
    font-size: 4.4rem !important;
    font-weight: 300 !important;
    line-height: 1.15 !important;
    color: #0B192C !important;
    margin: 0 0 2rem 0 !important;
    max-width: 80rem !important;
}
.team-showcase__desc {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.6rem !important;
    line-height: 1.6 !important;
    color: #555555 !important;
    max-width: 68rem !important;
    margin: 0 !important;
}

/* Frameless High-End Portrait Grid */
.team-showcase__grid {
    display: grid !important;
    grid-template-columns: repeat(3, 1fr) !important;
    gap: 3.5rem !important;
    margin-bottom: 8rem !important;
}
@media screen and (max-width: 991px) {
    .team-showcase__grid {
        grid-template-columns: 1fr !important;
        gap: 4.5rem !important;
    }
}
.team-member {
    display: flex !important;
    flex-direction: column !important;
    position: relative !important;
    cursor: pointer !important;
}
.team-member__img-wrap {
    width: 100% !important;
    height: 46rem !important;
    border-radius: 1.2rem !important;
    overflow: hidden !important;
    background-color: #f2ede9 !important;
    position: relative !important;
    margin-bottom: 2.4rem !important;
    box-shadow: 0 1rem 3rem rgba(11, 25, 44, 0.06) !important;
}
.team-member__img {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    object-position: center top !important;
    filter: grayscale(15%) contrast(104%) !important;
    transition: transform 0.8s cubic-bezier(0.16, 1, 0.3, 1), filter 0.8s ease !important;
}
.team-member:hover .team-member__img {
    transform: scale(1.06) !important;
    filter: grayscale(0%) contrast(108%) !important;
}
.team-member__tag {
    position: absolute !important;
    top: 2rem !important;
    right: 2rem !important;
    background: rgba(255, 255, 255, 0.92) !important;
    backdrop-filter: blur(8px) !important;
    padding: 0.6rem 1.4rem !important;
    border-radius: 3rem !important;
    font-size: 1.15rem !important;
    font-weight: 600 !important;
    color: #0B192C !important;
    letter-spacing: 0.05em !important;
}
.team-member__info {
    display: flex !important;
    flex-direction: column !important;
}
.team-member__name {
    font-family: Ryhmesdisplay, Arial, sans-serif !important;
    font-size: 2.5rem !important;
    font-weight: 400 !important;
    color: #0B192C !important;
    margin: 0 0 0.5rem 0 !important;
    transition: color 0.3s ease !important;
}
.team-member:hover .team-member__name {
    color: #6B1D2F !important;
}
.team-member__role {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.4rem !important;
    font-weight: 600 !important;
    color: #6B1D2F !important;
    margin-bottom: 1.2rem !important;
    letter-spacing: 0.02em !important;
}
.team-member__bio {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.35rem !important;
    line-height: 1.55 !important;
    color: #666666 !important;
    margin: 0 !important;
}

/* Studio Workshop & Philosophy Banner */
.studio-banner {
    background: linear-gradient(135deg, #0B192C 0%, #152A4A 100%) !important;
    border-radius: 1.6rem !important;
    padding: 6rem 7rem !important;
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;
    gap: 5rem !important;
    box-shadow: 0 2rem 5rem rgba(11, 25, 44, 0.18) !important;
    position: relative !important;
    overflow: hidden !important;
}
@media screen and (max-width: 991px) {
    .studio-banner {
        flex-direction: column !important;
        align-items: flex-start !important;
        padding: 4rem !important;
        gap: 3.5rem !important;
    }
}
.studio-banner__quote {
    font-family: Ryhmesdisplay, Arial, sans-serif !important;
    font-size: 2.6rem !important;
    font-weight: 300 !important;
    line-height: 1.4 !important;
    color: #FFFFFF !important;
    max-width: 62rem !important;
    margin: 0 !important;
}
.studio-banner__stats {
    display: flex !important;
    gap: 4rem !important;
    border-left: 1px solid rgba(255, 255, 255, 0.2) !important;
    padding-left: 4rem !important;
}
@media screen and (max-width: 991px) {
    .studio-banner__stats {
        border-left: none !important;
        border-top: 1px solid rgba(255, 255, 255, 0.2) !important;
        padding-left: 0 !important;
        padding-top: 3rem !important;
        width: 100% !important;
        justify-content: space-between !important;
    }
}
.studio-stat__num {
    font-family: Ryhmesdisplay, Arial, sans-serif !important;
    font-size: 3.6rem !important;
    font-weight: 400 !important;
    color: #FFFFFF !important;
    margin-bottom: 0.4rem !important;
}
.studio-stat__label {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.2rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
    color: rgba(255, 255, 255, 0.7) !important;
}"""

new_html = """<section id="team" class="s is--team">
    <div class="c">
        <!-- Editorial Showcase Header -->
        <div class="team-showcase__header">
            <div class="team-showcase__subtitle">KAA WORKS COLLECTIVE</div>
            <h2 class="team-showcase__title">Mimari Aklın ve Sanatın Çok Disiplinli Sentezi</h2>
            <p class="team-showcase__desc">Her projenin arkasında teorik mimari araştırmayı, malzeme mühendisliğini ve zamansız mekansal estetiği bir araya getiren tutkulu bir mimar ve tasarımcı kadrosu yer alır.</p>
        </div>

        <!-- 3-Column Frameless Luxury Portrait Grid -->
        <div class="team-showcase__grid">
            <!-- Lead Architect 1 -->
            <div class="team-member">
                <div class="team-member__img-wrap">
                    <span class="team-member__tag">Kurucu Ortak</span>
                    <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=800&q=80" alt="Kerem Ali Akbaş" class="team-member__img" loading="lazy" />
                </div>
                <div class="team-member__info">
                    <h3 class="team-member__name">Kerem Ali Akbaş</h3>
                    <div class="team-member__role">Yüksek Mimar & Baş Tasarımcı</div>
                    <p class="team-member__bio">İleri strüktürel tasarım, parametrik kabuk mimarisi ve sürdürülebilir kamusal alan projelerinde 15 yılı aşkın tasarım liderliği.</p>
                </div>
            </div>

            <!-- Lead Architect 2 -->
            <div class="team-member">
                <div class="team-member__img-wrap">
                    <span class="team-member__tag">Tasarım Lidi</span>
                    <img src="https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=800&q=80" alt="Zeynep Selin Erdem" class="team-member__img" loading="lazy" />
                </div>
                <div class="team-member__info">
                    <h3 class="team-member__name">Zeynep Selin Erdem</h3>
                    <div class="team-member__role">İç Mekan & Konsept Direktörü</div>
                    <p class="team-member__bio">Malzeme dokularının mekansal psikolojiyle uyumu, duyusal mimari ve butik konut projelerinde estetik kürasyon sorumlu ortağı.</p>
                </div>
            </div>

            <!-- Lead Architect 3 -->
            <div class="team-member">
                <div class="team-member__img-wrap">
                    <span class="team-member__tag">Proje Lidi</span>
                    <img src="https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=800&q=80" alt="Mert Kaan Aydın" class="team-member__img" loading="lazy" />
                </div>
                <div class="team-member__info">
                    <h3 class="team-member__name">Mert Kaan Aydın</h3>
                    <div class="team-member__role">Kentsel Tasarım Koordinatörü</div>
                    <p class="team-member__bio">Büyük ölçekli kentsel peyzaj entegrasyonu, dijital fabrikasyon süreçleri ve şantiye mimari uygulama yönetiminde baş koordinatör.</p>
                </div>
            </div>
        </div>

        <!-- Studio Culture & Philosophy Banner -->
        <div class="studio-banner">
            <h3 class="studio-banner__quote">"Tasarım masa başında değil, malzemenin doğasıyla atölyede ve şantiyede temas edildiğinde ruh kazanır."</h3>
            <div class="studio-banner__stats">
                <div class="studio-stat">
                    <div class="studio-stat__num">+15 Yıl</div>
                    <div class="studio-stat__label">Deneyim</div>
                </div>
                <div class="studio-stat">
                    <div class="studio-stat__num">30+</div>
                    <div class="studio-stat__label">Ödüllü Eser</div>
                </div>
            </div>
        </div>
    </div>
</section>"""

# 1. Replace CSS
css_start = content.find(".s.is--team {")
if css_start != -1:
    css_end = content.find("</style>", css_start)
    content = content[:css_start] + new_css + "\n" + content[css_end:]

# 2. Replace HTML
html_start = content.rfind('<section id="team"')
if html_start != -1:
    html_end = content.find('</section>', html_start) + len('</section>')
    content = content[:html_start] + new_html + content[html_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully redesigned the Ekibimiz section into a luxury architectural collective showcase!")
