import re

html_path = r"c:\Users\emin\Desktop\serat\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Navbar link replacements
content = content.replace('href="index.html#values"', 'href="#values"')
content = content.replace('href="index.html#projects"', 'href="#projects"')
content = content.replace('href="index.html#history"', 'href="#history"')
content = content.replace('href="index.html#community"', 'href="#community"')
content = content.replace('href="index.html#contact"', 'href="#contact"')
content = content.replace('href="index.html"', 'href="#hero"')

# 2. CSS Style overrides (Burgundy, White, Dark Blue, Team Grid)
css_overrides = """
<!-- KAA Works Premium Styling Overrides -->
<style>
:root {
    --color-burgundy: #6B1D2F !important;    /* Deep Burgundy (Bordo) */
    --color-burgundy-hover: #541624 !important;
    --color-dark-blue: #0B192C !important;   /* Deep Dark Blue (Hafif Koyu Mavi) */
    --color-off-white: #FAF9F6 !important;    /* Alçı Beyazı */
    --color-gray: #7E828A !important;
}

/* Base theme backgrounds smoothly morphing */
body[data-theme=light] {
    --color-text: #0B192C !important;
    --color-background-base: #FAF9F6 !important;
    --color-background-gradient: linear-gradient(180deg, #F3F1EC 0%, #FAF9F6 100%) !important;
}
body[data-theme=white] {
    --color-text: #0B192C !important;
    --color-background-base: #FFFFFF !important;
    --color-background-gradient: linear-gradient(180deg, #FFFFFF 0%, #FFFFFF 100%) !important;
}
body[data-theme=dark] {
    --color-text: #FAF9F6 !important;
    --color-background-base: #6B1D2F !important; /* Rich deep burgundy */
    --color-background-gradient: linear-gradient(180deg, #4A0E17 0%, #6B1D2F 100%) !important;
}
body[data-theme=blue] {
    --color-text: #FAF9F6 !important;
    --color-background-base: #0B192C !important; /* Deep dark blue */
    --color-background-gradient: linear-gradient(180deg, #07111E 0%, #0B192C 100%) !important;
}

/* Global button overrides */
.button {
    background-color: #6B1D2F !important;
    color: #FAF9F6 !important;
    border-color: #6B1D2F !important;
    transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1) !important;
}
.button:hover {
    background-color: #0B192C !important;
    border-color: #0B192C !important;
    color: #FAF9F6 !important;
}

/* Header button specific (Bize Ulaşın background Bordo) */
.header__cta .button {
    background-color: #6B1D2F !important;
    color: #FAF9F6 !important;
    border-color: #6B1D2F !important;
}
.header__cta .button:hover {
    background-color: #0B192C !important;
    border-color: #0B192C !important;
}

/* Team Section Styles */
.team__grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 30px;
    margin-top: 40px;
}
.team__card {
    display: flex;
    flex-direction: column;
    gap: 15px;
}
.team__img-wrapper {
    width: 100%;
    height: 320px;
    overflow: hidden;
    border-radius: 4px;
    background: #e0e0e0;
    position: relative;
    border: 1px solid var(--border-color);
}
.team__img-wrapper img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(100%);
    transition: all 0.5s cubic-bezier(0.25, 1, 0.5, 1);
}
.team__card:hover .team__img-wrapper img {
    filter: grayscale(0%);
    transform: scale(1.03);
}
.team__name {
    font-size: 1.8rem;
    font-weight: 600;
    color: var(--color-text);
}
.team__role {
    font-size: 1.1rem;
    color: var(--text-secondary);
    opacity: 0.7;
    letter-spacing: 1px;
    text-transform: uppercase;
}

@media (max-width: 991px) {
    .team__grid {
        grid-template-columns: repeat(2, 1fr) !important;
    }
}
@media (max-width: 479px) {
    .team__grid {
        grid-template-columns: 1fr !important;
    }
}
</style>
"""

# Insert CSS overrides before </head>
content = content.replace("</head>", css_overrides + "</head>")

# 3. Add Team section before contact section
team_section_html = """
<section id="team" data-scroll="" data-theme="white" class="s is--team" style="padding: 120px 0; background-color: var(--color-background-base); border-top: 1px solid var(--border-color);">
    <div class="c" style="max-width: 1200px; margin: 0 auto;">
        <div class="section__header" style="margin-bottom: 50px;">
            <div class="section__subtitle" style="font-size: 1.4rem; letter-spacing: 2px; text-transform: uppercase; opacity: 0.6; margin-bottom: 10px;">EKİBİMİZ</div>
            <h2 class="section__title u-title-anim" style="font-size: 4rem; font-family: var(--font-heading); font-weight: 700; color: var(--color-text);">Tasarım Ekibimiz</h2>
        </div>
        
        <div class="team__grid">
            <!-- Member 1 -->
            <div class="team__card">
                <div class="team__img-wrapper">
                    <img src="assets/team1.png" alt="Kürşat Kaan A." />
                </div>
                <div style="display: flex; flex-direction: column; gap: 4px;">
                    <div class="team__name">Kürşat Kaan A.</div>
                    <div class="team__role">Kurucu &amp; Baş Mimar</div>
                </div>
            </div>
            <!-- Member 2 -->
            <div class="team__card">
                <div class="team__img-wrapper">
                    <img src="assets/team2.png" alt="Aylin Gün" />
                </div>
                <div style="display: flex; flex-direction: column; gap: 4px;">
                    <div class="team__name">Aylin Gün</div>
                    <div class="team__role">Kıdemli Mimar</div>
                </div>
            </div>
            <!-- Member 3 -->
            <div class="team__card">
                <div class="team__img-wrapper">
                    <img src="assets/team3.png" alt="Alperen Koç" />
                </div>
                <div style="display: flex; flex-direction: column; gap: 4px;">
                    <div class="team__name">Alperen Koç</div>
                    <div class="team__role">Parametrik Tasarım Uzmanı</div>
                </div>
            </div>
            <!-- Member 4 -->
            <div class="team__card">
                <div class="team__img-wrapper">
                    <img src="assets/team4.png" alt="Zeynep Yılmaz" />
                </div>
                <div style="display: flex; flex-direction: column; gap: 4px;">
                    <div class="team__name">Zeynep Yılmaz</div>
                    <div class="team__role">İç Mimar</div>
                </div>
            </div>
        </div>
    </div>
</section>
"""

# Insert Team section right before contact section
content = content.replace('</section><section id="contact"', f'</section>{team_section_html}<section id="contact"')

# 4. Shorten / Trim Footer (Remove raise-w and form, make it clean)
trimmed_footer_html = """
<footer data-scroll-call="toggleColorTheme, Scroll" data-scroll="" data-theme="dark" data-scroll-repeat="" data-scroll-offset="75%, 0%" class="s is--footer">
    <div class="c">
        <div class="footer-w" style="padding: 60px 0 40px 0;">
            <div class="w-layout-grid footer" style="grid-template-columns: 1fr; text-align: center; gap: 20px; justify-items: center;">
                <div class="social-w" style="align-items: center;">
                    <div class="social__header" style="margin-bottom: 12px; font-family: var(--font-heading); font-size: 1.8rem; letter-spacing: 1px;">Sosyal Medya</div>
                    <div style="display: flex; gap: 30px;">
                        <a href="https://www.instagram.com/kaaworks" target="_blank" class="social__link" style="font-size: 1.4rem;">Instagram</a>
                        <a href="https://www.linkedin.com/company/kaaworks" target="_blank" class="social__link" style="font-size: 1.4rem;">LinkedIn</a>
                        <a href="https://x.com/kaaworks" target="_blank" class="social__link" style="font-size: 1.4rem;">X</a>
                    </div>
                </div>
            </div>
            <div data-scroll-repeat="" data-module-scramble="legal" data-scroll="" data-scroll-call="toggle,Scramble,legal" data-scramble-stagger="0.5" class="w-layout-grid footer__legal-w" style="margin-top: 40px; border-top: 1px solid rgba(255,255,255,0.08); padding-top: 25px; display: flex; justify-content: space-between; font-size: 1.2rem; opacity: 0.6;">
                <div>KAA Works 2026 ©</div>
                <a href="https://kaaworks.com/" class="legal__link">KAA Works Tasarım Atölyesi.</a>
            </div>
        </div>
    </div>
</footer>
"""

# Replace old footer with trimmed footer
footer_pattern = r'<footer.*?>.*?</footer>'
content = re.sub(footer_pattern, trimmed_footer_html, content, flags=re.DOTALL)

# 5. JS smooth scrolling direct links override
js_scroller = """
<script>
document.addEventListener('DOMContentLoaded', () => {
    // Wait for locomotive scroll or lenis to bind
    setTimeout(() => {
        const links = document.querySelectorAll('a[href^="#"]');
        links.forEach(link => {
            link.addEventListener('click', (e) => {
                const targetId = link.getAttribute('href');
                if (targetId === '#' || targetId === '') return;
                const targetEl = document.querySelector(targetId);
                if (targetEl) {
                    e.preventDefault();
                    console.log("Scrolling directly to", targetId);
                    
                    // Webflow + Locomotive scroll custom scrolling
                    if (window.locomotiveScroll) {
                        window.locomotiveScroll.scrollTo(targetEl);
                    } else if (window.lenis) {
                        window.lenis.scrollTo(targetEl);
                    } else if (window.scroll) {
                        // fallback check
                        targetEl.scrollIntoView({ behavior: 'smooth' });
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

# Insert smooth scroll helper before </body>
content = content.replace("</body>", js_scroller + "</body>")

# Write changes back
with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("HTML successfully modified with Burgundy theme, team section, smooth scrolls, and trimmed footer!")
