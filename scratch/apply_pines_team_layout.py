with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

pines_style_team_html = """<section id="team" class="s is--team">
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
                <div class="team__icon-burst">✻</div>
                <div class="team__portrait-w">
                    <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Kerem Ali Akın" class="team__portrait" loading="lazy" />
                </div>
                <h3 class="team__person-name">Kerem Ali Akın</h3>
                <div class="team__person-role">Msc. Architect, Kurucu Ortak</div>
            </div>
            
            <!-- Founder 2 -->
            <div class="team__person-card">
                <div class="team__icon-burst">✻</div>
                <div class="team__portrait-w">
                    <img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Zeynep Selin Erdem" class="team__portrait" loading="lazy" />
                </div>
                <h3 class="team__person-name">Zeynep Selin Erdem</h3>
                <div class="team__person-role">Msc. Architect, Kurucu Ortak</div>
            </div>
            
            <!-- Studio Workspace Photo (Wide) -->
            <div class="team__studio-card">
                <div class="team__studio-img-w">
                    <img src="https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&amp;fit=crop&amp;w=1200&q=80" alt="KAA Works Karaköy Stüdyo" class="team__studio-img" loading="lazy" />
                </div>
            </div>
        </div>
        
        <!-- Manifesto Quote Block -->
        <div class="team__quote-w">
            <div class="team__quote-icon">“</div>
            <div class="team__quote-text">Her proje mimariyi yeniden düşünmek için bir fırsattır — salt somut binalar değil, insan ve mekan tarafından şekillendirilen yaşayan, gelişen hikayeler tasarlıyoruz.</div>
        </div>
    </div>
</section>"""

idx_start = content.find('<section id="team"')
if idx_start != -1:
    idx_end = content.find('</section>', idx_start)
    if idx_end != -1:
        content = content[:idx_start] + pines_style_team_html + content[idx_end+len('</section>'):]

# Update CSS for Pines inspired layout
pines_team_css = """/* Architectural What We Do / Studio Section Styles - Pines Inspired */
.s.is--team {
    padding-top: 11rem !important;
    padding-bottom: 14rem !important;
    background-color: #FAF5F5 !important;
    position: relative;
    z-index: 2;
}
.team__header-split {
    display: grid;
    grid-template-columns: 1fr 1.15fr;
    gap: 6rem;
    align-items: flex-start;
    margin-bottom: 6.5rem;
}
.team__main-title {
    font-size: 4.8rem;
    line-height: 1.12;
    color: #1B1B1B;
    font-weight: 500;
    margin: 0;
}
.team__header-right {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}
.team__main-desc {
    font-size: 1.85rem;
    line-height: 1.6;
    color: #444444;
    margin-bottom: 2.2rem;
}
.team__badge {
    display: inline-block;
    padding: 0.8rem 1.8rem;
    background-color: #1B1B1B;
    color: #FFFFFF;
    font-size: 1.3rem;
    font-weight: 500;
    border-radius: 0.4rem;
    letter-spacing: 0.03em;
}
.team__asym-grid {
    display: grid;
    grid-template-columns: 1fr 1fr 2.15fr;
    gap: 3.2rem;
    align-items: stretch;
    margin-bottom: 7.5rem;
}
.team__person-card {
    display: flex;
    flex-direction: column;
}
.team__icon-burst {
    color: #6B1D2F;
    font-size: 2rem;
    line-height: 1;
    margin-bottom: 1rem;
    font-weight: bold;
}
.team__portrait-w {
    width: 100%;
    aspect-ratio: 1 / 1.05;
    border-radius: 0.6rem;
    overflow: hidden;
    background-color: #EAE2E2;
    margin-bottom: 1.6rem;
    box-shadow: 0 8px 20px rgba(0,0,0,0.05);
}
.team__portrait {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(100%) contrast(1.08);
    transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1), filter 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}
.team__person-card:hover .team__portrait {
    transform: scale(1.06);
    filter: grayscale(0%) contrast(1);
}
.team__person-name {
    font-size: 1.85rem;
    font-weight: 600;
    color: #6B1D2F;
    margin-bottom: 0.4rem;
    transition: color 0.3s ease;
}
.team__person-role {
    font-size: 1.35rem;
    color: #666666;
    font-weight: 400;
}
.team__studio-card {
    display: flex;
    height: 100%;
}
.team__studio-img-w {
    width: 100%;
    height: 100%;
    min-height: 32rem;
    border-radius: 0.6rem;
    overflow: hidden;
    box-shadow: 0 10px 30px rgba(0,0,0,0.07);
}
.team__studio-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(40%) contrast(1.05);
    transition: transform 0.8s cubic-bezier(0.16, 1, 0.3, 1), filter 0.8s cubic-bezier(0.16, 1, 0.3, 1);
}
.team__studio-card:hover .team__studio-img {
    transform: scale(1.04);
    filter: grayscale(0%) contrast(1);
}
.team__quote-w {
    display: flex;
    gap: 3.5rem;
    align-items: flex-start;
    max-width: 92rem;
    margin: 0 auto;
    padding-top: 5rem;
}
.team__quote-icon {
    font-size: 8.5rem;
    line-height: 0.75;
    color: #1B1B1B;
    font-family: Ryhmesdisplay, Georgia, serif;
    font-weight: 700;
    flex-shrink: 0;
}
.team__quote-text {
    font-size: 2.35rem;
    line-height: 1.45;
    color: #1B1B1B;
    font-weight: 400;
}
@media screen and (max-width: 991px) {
    .team__header-split {
        grid-template-columns: 1fr;
        gap: 3rem;
    }
    .team__asym-grid {
        grid-template-columns: 1fr 1fr;
    }
    .team__studio-card {
        grid-column: 1 / -1;
    }
    .team__studio-img-w {
        min-height: 36rem;
    }
}
@media screen and (max-width: 600px) {
    .team__asym-grid {
        grid-template-columns: 1fr;
    }
    .team__quote-w {
        flex-direction: column;
        gap: 2rem;
    }
}
"""

idx_css = content.find("/* Architectural Team & About Section Styles")
if idx_css != -1:
    idx_css_end = content.find("/* Tighten Contact CTA Section Spacing", idx_css)
    if idx_css_end != -1:
        content = content[:idx_css] + pines_team_css + "\n" + content[idx_css_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied Pines-inspired What We Do studio section.")
