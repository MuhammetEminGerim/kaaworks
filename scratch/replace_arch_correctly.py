with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

idx_arch = content.find('<section class="s is--architecture">')
if idx_arch != -1:
    idx_arch_end = content.find('<footer', idx_arch)
    if idx_arch_end != -1:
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
        content = content[:idx_arch] + team_html + content[idx_arch_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Team section successfully replaced <section class='s is--architecture'>.")
