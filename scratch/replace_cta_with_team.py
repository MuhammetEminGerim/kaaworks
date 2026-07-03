with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add "Ekibimiz" link to navbar right after "Sergiler"
old_nav = 'div nav__item="">Sergiler</div></a></li></ul>'
new_nav = 'div nav__item="">Sergiler</div></a></li><li class="header__item"><a href="#team" data-anchors-nav="link" aria-label="team" role="button" class="header_link w-inline-block"><div nav__item="">Ekibimiz</div></a></li></ul>'
if old_nav in content and "Ekibimiz" not in content:
    content = content.replace(old_nav, new_nav)

# 2. Prepare the new Team / About Section
team_section_html = """<section id="team" class="s is--team">
    <div class="c">
        <div class="section__header" style="max-width: 65rem; margin-bottom: 6rem;">
            <div class="section__subtitle u-text-h4" style="color: #6B1D2F !important; font-weight: 600; font-size: 1.4rem; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 1.5rem;">KADROMUZ &amp; BİZ KİMİZ</div>
            <h2 class="section__title u-text-h2" style="font-size: 4.5rem; line-height: 1.15; color: #1B1B1B; margin-bottom: 2rem;">Tasarım Gücümüz ve Kolektif Aklımız.</h2>
            <p class="section__desc paragraph-l" style="font-size: 1.8rem; line-height: 1.6; color: #555555;">KAA Works, mimariden kentsel peyzaja, iç mekan kurgusundan dijital fabrikasyona uzanan disiplinlerarası uzmanlığa sahip tutkulu bir kadroyla çalışır. Her mekan, estetik mükemmellik ve ileri mühendislik duyarlılığıyla hayat bulur.</p>
        </div>
        
        <div class="team__grid">
            <!-- Team Member 1 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Kerem Ali Akın" class="team__img" loading="lazy" />
                </div>
                <div class="team__info">
                    <div class="team__role">Kurucu &amp; Baş Mimar</div>
                    <h3 class="team__name">Kerem Ali Akın</h3>
                    <p class="team__bio">Kavramsal mimari ve parametrik strüktür tasarımı üzerine 15 yılı aşkın küresel vizyon ve liderlik.</p>
                </div>
            </div>
            
            <!-- Team Member 2 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Zeynep Selin Erdem" class="team__img" loading="lazy" />
                </div>
                <div class="team__info">
                    <div class="team__role">İç Mimari &amp; Tasarım Direktörü</div>
                    <h3 class="team__name">Zeynep Selin Erdem</h3>
                    <p class="team__bio">Doğal malzemeler, akustik dokular ve atmosferik ışık kurgusunda insan odaklı estetik yaklaşım.</p>
                </div>
            </div>
            
            <!-- Team Member 3 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Mert Can Öztürk" class="team__img" loading="lazy" />
                </div>
                <div class="team__info">
                    <div class="team__role">İleri Strüktür &amp; Dijital Fabrikasyon Şefi</div>
                    <h3 class="team__name">Mert Can Öztürk</h3>
                    <p class="team__bio">Yenilikçi sürdürülebilir yapı sistemleri, robotik imalat süreçleri ve mimari teknoloji lideri.</p>
                </div>
            </div>
            
            <!-- Team Member 4 -->
            <div class="team__card">
                <div class="team__img-w">
                    <img src="https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&amp;fit=crop&amp;w=700&amp;q=80" alt="Elif Su Atalay" class="team__img" loading="lazy" />
                </div>
                <div class="team__info">
                    <div class="team__role">Kentsel Tasarım &amp; Peyzaj Yöneticisi</div>
                    <h3 class="team__name">Elif Su Atalay</h3>
                    <p class="team__bio">Biyofilik tasarım felsefesiyle kentsel ekosistemleri yapılı çevreyle bütünleştiren vizyoner.</p>
                </div>
            </div>
        </div>
    </div>
</section>"""

# Replace <section id="contact" ...> up to </section> with team_section_html
idx_contact = content.find('<section id="contact"')
if idx_contact != -1:
    idx_end = content.find('</section>', idx_contact)
    if idx_end != -1:
        content = content[:idx_contact] + team_section_html + content[idx_end+len('</section>'):]

# 3. Add CSS styling for team section
team_css = """/* Architectural Team & About Section Styles */
.s.is--team {
    padding-top: 10rem !important;
    padding-bottom: 14rem !important;
    background-color: #FAF5F5 !important;
    position: relative;
    z-index: 2;
}
.team__grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(27rem, 1fr));
    gap: 3.5rem;
}
.team__card {
    display: flex;
    flex-direction: column;
    group: hover;
    cursor: pointer;
}
.team__img-w {
    width: 100%;
    aspect-ratio: 3.8 / 4.8;
    border-radius: 1.2rem;
    overflow: hidden;
    margin-bottom: 2.2rem;
    background-color: #EAE2E2;
    box-shadow: 0 10px 30px rgba(0,0,0,0.06);
}
.team__img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.7s cubic-bezier(0.16, 1, 0.3, 1);
}
.team__card:hover .team__img {
    transform: scale(1.06);
}
.team__info {
    display: flex;
    flex-direction: column;
}
.team__role {
    font-size: 1.35rem;
    font-weight: 600;
    color: #6B1D2F;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}
.team__name {
    font-size: 2.4rem;
    font-weight: 500;
    color: #1B1B1B;
    line-height: 1.25;
    margin-bottom: 1rem;
    transition: color 0.3s ease;
}
.team__card:hover .team__name {
    color: #6B1D2F;
}
.team__bio {
    font-size: 1.5rem;
    line-height: 1.55;
    color: #666666;
}
@media screen and (max-width: 767px) {
    .team__grid {
        grid-template-columns: 1fr;
        gap: 4.5rem;
    }
}
"""

if "Architectural Team & About Section Styles" not in content:
    idx = content.find("/* Tighten Contact CTA Section Spacing")
    if idx != -1:
        content = content[:idx] + team_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Replaced Contact section with Team/About section and added navbar link.")
