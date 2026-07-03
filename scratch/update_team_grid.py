with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the team section with the 4-column studio layout
new_team_html = """<section id="team" class="s is--team">
    <div class="c">
        <div class="section__header" style="max-width: 75rem; margin: 0 auto 6.5rem auto; text-align: center;">
            <div class="section__subtitle u-text-h4" style="color: #6B1D2F !important; font-weight: 600; font-size: 1.3rem; letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 1.2rem;">KADROMUZ &amp; BİZ KİMİZ</div>
            <h2 class="section__title u-text-h2" style="font-size: 4.6rem; line-height: 1.15; color: #1B1B1B; margin-bottom: 1.8rem;">Tasarım Gücümüz ve Kolektif Aklımız.</h2>
            <p class="section__desc paragraph-l" style="font-size: 1.7rem; line-height: 1.6; color: #555555; max-width: 68rem; margin: 0 auto;">KAA Works, mimariden kentsel peyzaja, iç mekan kurgusundan dijital fabrikasyona uzanan disiplinlerarası uzmanlığa sahip tutkulu bir kadroyla çalışır. Her mekan, estetik mükemmellik ve ileri mühendislik duyarlılığıyla hayat bulur.</p>
        </div>
        
        <div class="team__grid">
            <!-- Team Member 1 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Kerem Ali Akın" class="team__img" loading="lazy" />
                    <div class="team__overlay"></div>
                </div>
                <div class="team__info">
                    <div class="team__role">Kurucu &amp; Baş Mimar</div>
                    <h3 class="team__name">Kerem Ali Akın</h3>
                    <p class="team__bio">Kavramsal mimari ve parametrik strüktür tasarımı üzerine 15 yılı aşkın küresel vizyon.</p>
                </div>
            </div>
            
            <!-- Team Member 2 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Zeynep Selin Erdem" class="team__img" loading="lazy" />
                    <div class="team__overlay"></div>
                </div>
                <div class="team__info">
                    <div class="team__role">İç Mimari &amp; Tasarım Direktörü</div>
                    <h3 class="team__name">Zeynep Selin Erdem</h3>
                    <p class="team__bio">Doğal malzemeler, akustik dokular ve atmosferik ışık kurgusunda insan odaklı yaklaşım.</p>
                </div>
            </div>
            
            <!-- Team Member 3 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Mert Can Öztürk" class="team__img" loading="lazy" />
                    <div class="team__overlay"></div>
                </div>
                <div class="team__info">
                    <div class="team__role">İleri Strüktür &amp; Dijital Şef</div>
                    <h3 class="team__name">Mert Can Öztürk</h3>
                    <p class="team__bio">Yenilikçi sürdürülebilir yapı sistemleri, robotik imalat süreçleri ve mimari teknoloji.</p>
                </div>
            </div>
            
            <!-- Team Member 4 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Elif Su Atalay" class="team__img" loading="lazy" />
                    <div class="team__overlay"></div>
                </div>
                <div class="team__info">
                    <div class="team__role">Peyzaj &amp; Kentsel Tasarım</div>
                    <h3 class="team__name">Elif Su Atalay</h3>
                    <p class="team__bio">Biyofilik tasarım felsefesiyle kentsel ekosistemleri yapılı çevreyle bütünleştiren vizyoner.</p>
                </div>
            </div>
        </div>
    </div>
</section>"""

idx_start = content.find('<section id="team"')
if idx_start != -1:
    idx_end = content.find('</section>', idx_start)
    if idx_end != -1:
        content = content[:idx_start] + new_team_html + content[idx_end+len('</section>'):]

# Update CSS for 4-column studio layout with grayscale aesthetic
new_team_css = """/* Architectural Team & About Section Styles - 4 Column Studio Layout */
.s.is--team {
    padding-top: 10rem !important;
    padding-bottom: 14rem !important;
    background-color: #FAF5F5 !important;
    position: relative;
    z-index: 2;
}
.team__grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 2.6rem;
}
.team__card {
    display: flex;
    flex-direction: column;
    cursor: pointer;
}
.team__img-w {
    width: 100%;
    aspect-ratio: 3.5 / 4.5;
    border-radius: 1rem;
    overflow: hidden;
    margin-bottom: 2rem;
    background-color: #EAE2E2;
    position: relative;
    box-shadow: 0 10px 25px rgba(0,0,0,0.05);
}
.team__img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(100%) contrast(1.08);
    transition: transform 0.7s cubic-bezier(0.16, 1, 0.3, 1), filter 0.7s cubic-bezier(0.16, 1, 0.3, 1);
}
.team__card:hover .team__img {
    transform: scale(1.07);
    filter: grayscale(0%) contrast(1);
}
.team__info {
    display: flex;
    flex-direction: column;
    padding: 0 0.4rem;
}
.team__role {
    font-size: 1.15rem;
    font-weight: 600;
    color: #6B1D2F;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}
.team__name {
    font-size: 2.2rem;
    font-weight: 500;
    color: #1B1B1B;
    line-height: 1.25;
    margin-bottom: 0.8rem;
    transition: color 0.3s ease;
}
.team__card:hover .team__name {
    color: #6B1D2F;
}
.team__bio {
    font-size: 1.38rem;
    line-height: 1.55;
    color: #666666;
}
@media screen and (max-width: 991px) {
    .team__grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 3.5rem;
    }
}
@media screen and (max-width: 550px) {
    .team__grid {
        grid-template-columns: 1fr;
        gap: 4rem;
    }
}
"""

idx_css = content.find("/* Architectural Team & About Section Styles")
if idx_css != -1:
    idx_css_end = content.find("/* Tighten Contact CTA Section Spacing", idx_css)
    if idx_css_end != -1:
        content = content[:idx_css] + new_team_css + "\n" + content[idx_css_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated Team section to sleek 4-column grayscale architectural grid.")
