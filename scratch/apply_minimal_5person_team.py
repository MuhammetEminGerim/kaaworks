with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

new_css = """/* Ultra-Minimal 5-Person Studio Showcase (Reference Inspired) */
.s.is--team {
    padding: 11rem 0 13rem 0 !important;
    background-color: #FFFFFF !important;
    color: #0B192C !important;
    position: relative !important;
    overflow: hidden !important;
}
.team-min__header {
    display: grid !important;
    grid-template-columns: 1.1fr 0.9fr !important;
    gap: 7rem !important;
    align-items: start !important;
    margin-bottom: 8.5rem !important;
    padding-bottom: 5.5rem !important;
    border-bottom: 1px solid rgba(11, 25, 44, 0.1) !important;
}
@media screen and (max-width: 991px) {
    .team-min__header {
        grid-template-columns: 1fr !important;
        gap: 3rem !important;
    }
}
.team-min__title {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 4.8rem !important;
    font-weight: 500 !important;
    line-height: 1.1 !important;
    letter-spacing: -0.02em !important;
    color: #0B192C !important;
    margin: 0 !important;
}
@media screen and (max-width: 768px) {
    .team-min__title {
        font-size: 3.6rem !important;
    }
}
.team-min__desc-wrap {
    display: flex !important;
    flex-direction: column !important;
    align-items: flex-start !important;
}
.team-min__desc {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.7rem !important;
    line-height: 1.6 !important;
    color: #4A4A4A !important;
    margin: 0 0 2.8rem 0 !important;
}
.team-min__btn {
    display: inline-flex !important;
    align-items: center !important;
    background-color: #0B192C !important;
    color: #FFFFFF !important;
    padding: 1.3rem 2.8rem !important;
    border-radius: 4rem !important;
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.35rem !important;
    font-weight: 500 !important;
    text-decoration: none !important;
    transition: background-color 0.3s ease, transform 0.3s ease !important;
}
.team-min__btn:hover {
    background-color: #6B1D2F !important;
    transform: translateY(-2px) !important;
}

/* 3-Column Asymmetrical Grid */
.team-min__grid {
    display: grid !important;
    grid-template-columns: repeat(3, 1fr) !important;
    column-gap: 4rem !important;
    row-gap: 6rem !important;
    margin-bottom: 10rem !important;
}
@media screen and (max-width: 991px) {
    .team-min__grid {
        grid-template-columns: repeat(2, 1fr) !important;
    }
}
@media screen and (max-width: 600px) {
    .team-min__grid {
        grid-template-columns: 1fr !important;
    }
}

.team-min__card {
    display: flex !important;
    flex-direction: column !important;
    position: relative !important;
}
.team-min__img-w {
    width: 100% !important;
    aspect-ratio: 1 / 1 !important;
    background-color: #EFEAE8 !important;
    border-radius: 0.4rem !important;
    overflow: visible !important;
    position: relative !important;
    margin-bottom: 2rem !important;
}
.team-min__img-inner {
    width: 100% !important;
    height: 100% !important;
    border-radius: 0.4rem !important;
    overflow: hidden !important;
}
.team-min__img {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    object-position: center !important;
    filter: grayscale(100%) !important;
    transition: filter 0.5s ease, transform 0.6s cubic-bezier(0.16, 1, 0.3, 1) !important;
}
.team-min__card:hover .team-min__img {
    filter: grayscale(0%) !important;
    transform: scale(1.04) !important;
}
.team-min__badge-icon {
    position: absolute !important;
    top: -1.4rem !important;
    left: -1.4rem !important;
    width: 3.2rem !important;
    height: 3.2rem !important;
    border-radius: 50% !important;
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    z-index: 5 !important;
    box-shadow: 0 4px 12px rgba(107, 29, 47, 0.25) !important;
}
.team-min__name {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.65rem !important;
    font-weight: 600 !important;
    color: #6B1D2F !important;
    margin: 0 0 0.4rem 0 !important;
    transition: color 0.3s ease !important;
}
.team-min__card:hover .team-min__name {
    color: #0B192C !important;
}
.team-min__role {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.35rem !important;
    color: #555555 !important;
    font-weight: 400 !important;
    margin: 0 !important;
}

/* Wide Studio Workspace Card Spanning 2 Columns */
.team-min__studio {
    grid-column: span 2 !important;
    display: flex !important;
    flex-direction: column !important;
}
@media screen and (max-width: 600px) {
    .team-min__studio {
        grid-column: span 1 !important;
    }
}
.team-min__studio-img-w {
    width: 100% !important;
    aspect-ratio: 2.1 / 1 !important;
    background-color: #EFEAE8 !important;
    border-radius: 0.4rem !important;
    overflow: hidden !important;
    margin-bottom: 2rem !important;
}
.team-min__studio-img {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    filter: grayscale(100%) !important;
    transition: filter 0.6s ease, transform 0.6s ease !important;
}
.team-min__studio:hover .team-min__studio-img {
    filter: grayscale(0%) !important;
    transform: scale(1.03) !important;
}

/* Minimalist Quote Footer */
.team-min__quote-box {
    display: flex !important;
    align-items: flex-start !important;
    gap: 4rem !important;
    padding-top: 4rem !important;
    border-top: 1px solid rgba(11, 25, 44, 0.1) !important;
}
@media screen and (max-width: 768px) {
    .team-min__quote-box {
        flex-direction: column !important;
        gap: 2rem !important;
    }
}
.team-min__quote-mark {
    font-family: Georgia, serif !important;
    font-size: 8rem !important;
    line-height: 0.75 !important;
    font-weight: 700 !important;
    color: #0B192C !important;
    flex-shrink: 0 !important;
}
.team-min__quote-text {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 2.4rem !important;
    line-height: 1.5 !important;
    font-weight: 400 !important;
    color: #1A1A1A !important;
    max-width: 82rem !important;
    margin: 0 !important;
}
@media screen and (max-width: 768px) {
    .team-min__quote-text {
        font-size: 1.9rem !important;
    }
}"""

new_html = """<section id="team" class="s is--team">
    <div class="c">
        <!-- Minimal Split Header -->
        <div class="team-min__header">
            <h2 class="team-min__title">KAA Works'te<br/>Neler Yapıyoruz?</h2>
            <div class="team-min__desc-wrap">
                <p class="team-min__desc">KAA Works olarak Karaköy'deki stüdyomuzda mimari tasarım, iç mekan kurgusu ve kentsel danışmanlığı; zanaat, kolektif akıl ve kalıcı etki odağıyla yürütüyoruz.</p>
                <a href="#contact" class="team-min__btn">Stüdyomuzla Tanışın</a>
            </div>
        </div>

        <!-- 5 Minimal Employees + 1 Wide Studio Photo -->
        <div class="team-min__grid">
            <!-- Employee 1 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=600&q=80" alt="Kerem Ali Akbaş" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Kerem Ali Akbaş</h3>
                <p class="team-min__role">Yüksek Mimar, Kurucu Ortak</p>
            </div>

            <!-- Employee 2 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=600&q=80" alt="Zeynep Selin Erdem" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Zeynep Selin Erdem</h3>
                <p class="team-min__role">Yüksek Mimar, Kurucu Ortak</p>
            </div>

            <!-- Employee 3 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=600&q=80" alt="Mert Kaan Aydın" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Mert Kaan Aydın</h3>
                <p class="team-min__role">Kentsel Tasarım Direktörü</p>
            </div>

            <!-- Employee 4 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=600&q=80" alt="Elif Nazlı Kaya" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Elif Nazlı Kaya</h3>
                <p class="team-min__role">İç Mekan & Konsept Mimar</p>
            </div>

            <!-- Employee 5 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=600&q=80" alt="Burak Emre Çelik" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Burak Emre Çelik</h3>
                <p class="team-min__role">Parametrik Tasarım Uzmanı</p>
            </div>

            <!-- Wide Studio Workspace Showcase (Spans 2 columns) -->
            <div class="team-min__studio">
                <div class="team-min__studio-img-w">
                    <img src="https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1000&q=80" alt="KAA Works Çalışma Ofisi" class="team-min__studio-img" loading="lazy" />
                </div>
                <h3 class="team-min__name">Karaköy Tasarım Stüdyomuz</h3>
                <p class="team-min__role">Kolektif mimari çalışma alanımız ve malzeme laboratuvarımız</p>
            </div>
        </div>

        <!-- Minimalist Quote Block -->
        <div class="team-min__quote-box">
            <div class="team-min__quote-mark">“</div>
            <p class="team-min__quote-text">Her proje mimariyi yeniden düşünmek için bir fırsattır — yalnızca binalar değil, insan ve mekan tarafından şekillenen yaşayan, evrilen hikayeler tasarlıyoruz.</p>
        </div>
    </div>
</section>"""

# Replace CSS
css_start = content.find(".s.is--team {")
if css_start != -1:
    css_end = content.find("</style>", css_start)
    content = content[:css_start] + new_css + "\n" + content[css_end:]

# Replace HTML
html_start = content.rfind('<section id="team"')
if html_start != -1:
    html_end = content.find('</section>', html_start) + len('</section>')
    content = content[:html_start] + new_html + content[html_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully applied the ultra-minimal 5-person team section matching the reference design!")
