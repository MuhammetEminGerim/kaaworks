with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace CSS block for team-min__grid onwards up to .team-min__quote-box
old_css_part = """/* 3-Column Asymmetrical Grid */
.team-min__grid {
    display: grid !important;
    grid-template-columns: repeat(3, 1fr) !important;
    column-gap: 4rem !important;
    row-gap: 6rem !important;
    margin-bottom: 10rem !important;
}"""

new_css_part = """/* 5-Column Ultra-Compact Minimal Employee Grid */
.team-min__grid {
    display: grid !important;
    grid-template-columns: repeat(5, 1fr) !important;
    column-gap: 2.5rem !important;
    row-gap: 4rem !important;
    margin-bottom: 6rem !important;
}
@media screen and (max-width: 1100px) {
    .team-min__grid {
        grid-template-columns: repeat(3, 1fr) !important;
    }
}
@media screen and (max-width: 650px) {
    .team-min__grid {
        grid-template-columns: repeat(2, 1fr) !important;
    }
}

.team-min__card {
    display: flex !important;
    flex-direction: column !important;
    position: relative !important;
    max-width: 22rem !important;
}
.team-min__img-w {
    width: 100% !important;
    max-width: 21rem !important;
    aspect-ratio: 1 / 1 !important;
    background-color: #EFEAE8 !important;
    border-radius: 0.4rem !important;
    overflow: visible !important;
    position: relative !important;
    margin-bottom: 1.4rem !important;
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
    top: -1rem !important;
    left: -1rem !important;
    width: 2.6rem !important;
    height: 2.6rem !important;
    border-radius: 50% !important;
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    z-index: 5 !important;
    box-shadow: 0 3px 8px rgba(107, 29, 47, 0.25) !important;
}
.team-min__name {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.55rem !important;
    font-weight: 600 !important;
    color: #6B1D2F !important;
    margin: 0 0 0.3rem 0 !important;
    transition: color 0.3s ease !important;
}
.team-min__card:hover .team-min__name {
    color: #0B192C !important;
}
.team-min__role {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.25rem !important;
    color: #555555 !important;
    font-weight: 400 !important;
    line-height: 1.4 !important;
    margin: 0 !important;
}

/* Wide Studio Workspace Row Below Grid */
.team-min__studio-row {
    width: 100% !important;
    margin-bottom: 8.5rem !important;
}
.team-min__studio-img-w {
    width: 100% !important;
    height: 38rem !important;
    max-height: 42vh !important;
    background-color: #EFEAE8 !important;
    border-radius: 0.6rem !important;
    overflow: hidden !important;
    margin-bottom: 1.6rem !important;
}
.team-min__studio-img {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    filter: grayscale(100%) !important;
    transition: filter 0.6s ease, transform 0.6s ease !important;
}
.team-min__studio-row:hover .team-min__studio-img {
    filter: grayscale(0%) !important;
    transform: scale(1.02) !important;
}"""

idx_css_start = content.find("/* 3-Column Asymmetrical Grid */")
if idx_css_start != -1:
    idx_css_end = content.find("/* Minimalist Quote Footer */", idx_css_start)
    if idx_css_end != -1:
        content = content[:idx_css_start] + new_css_part + "\n\n/* Minimalist Quote Footer */" + content[idx_css_end + len("/* Minimalist Quote Footer */"):]

# Replace HTML grid block
old_html_grid_start = content.find("<!-- 5 Minimal Employees + 1 Wide Studio Photo -->")
if old_html_grid_start != -1:
    old_html_grid_end = content.find("<!-- Minimalist Quote Block -->", old_html_grid_start)
    if old_html_grid_end != -1:
        new_grid_html = """<!-- 5 Compact Minimal Employees Grid -->
        <div class="team-min__grid">
            <!-- Employee 1 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=400&q=80" alt="Kerem Ali Akbaş" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Kerem Ali Akbaş</h3>
                <p class="team-min__role">Yüksek Mimar, Kurucu Ortak</p>
            </div>

            <!-- Employee 2 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=400&q=80" alt="Zeynep Selin Erdem" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Zeynep Selin Erdem</h3>
                <p class="team-min__role">Yüksek Mimar, Kurucu Ortak</p>
            </div>

            <!-- Employee 3 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=400&q=80" alt="Mert Kaan Aydın" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Mert Kaan Aydın</h3>
                <p class="team-min__role">Kentsel Tasarım Lidi</p>
            </div>

            <!-- Employee 4 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=400&q=80" alt="Elif Nazlı Kaya" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Elif Nazlı Kaya</h3>
                <p class="team-min__role">İç Mekan & Konsept Lidi</p>
            </div>

            <!-- Employee 5 -->
            <div class="team-min__card">
                <div class="team-min__img-w">
                    <div class="team-min__badge-icon">
                        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <div class="team-min__img-inner">
                        <img src="https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&w=400&q=80" alt="Burak Emre Çelik" class="team-min__img" loading="lazy" />
                    </div>
                </div>
                <h3 class="team-min__name">Burak Emre Çelik</h3>
                <p class="team-min__role">Parametrik Tasarım Mimar</p>
            </div>
        </div>

        <!-- Wide Studio Workspace Showcase -->
        <div class="team-min__studio-row">
            <div class="team-min__studio-img-w">
                <img src="https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&w=1200&q=80" alt="KAA Works Çalışma Ofisi" class="team-min__studio-img" loading="lazy" />
            </div>
            <h3 class="team-min__name" style="font-size: 1.8rem !important; color: #0B192C !important;">Karaköy Tasarım Stüdyomuz</h3>
            <p class="team-min__role" style="font-size: 1.35rem !important;">Kolektif mimari çalışma alanımız, malzeme arşivi ve maket atölyesi</p>
        </div>

        <!-- Minimalist Quote Block -->"""
        content = content[:old_html_grid_start] + new_grid_html + content[old_html_grid_end + len("<!-- Minimalist Quote Block -->"):]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully resized employee photos to ultra-compact boutique dimensions (~200px) in a 5-column grid!")
