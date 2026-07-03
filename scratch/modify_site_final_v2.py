import re

html_path = r"c:\Users\emin\Desktop\serat\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. CSS Style overrides (Make Burgundy prominent, restore Webflow footer form styling)
css_overrides = """
<!-- KAA Works Premium Styling Overrides -->
<style>
:root {
    --color-burgundy: #6B1D2F !important;    /* Primary Burgundy (Bordo) */
    --color-burgundy-hover: #541624 !important;
    --color-dark-blue: #0B192C !important;   /* Deep Dark Blue (Koyu Mavi) */
    --color-off-white: #FAF5F5 !important;    /* Warm Rose-tinted White */
    --color-gray: #7E828A !important;
}

/* Background morphing theme configs */
body[data-theme=light] {
    --color-text: #0B192C !important;
    --color-background-base: #FAF5F5 !important;
    --color-background-gradient: linear-gradient(180deg, #F5EDED 0%, #FAF5F5 100%) !important;
}
body[data-theme=white] {
    --color-text: #0B192C !important;
    --color-background-base: #FFFFFF !important;
    --color-background-gradient: linear-gradient(180deg, #FFFFFF 0%, #FFFFFF 100%) !important;
}
body[data-theme=dark] {
    --color-text: #FAF5F5 !important;
    --color-background-base: #6B1D2F !important;
    --color-background-gradient: linear-gradient(180deg, #4A0E17 0%, #6B1D2F 100%) !important;
}
body[data-theme=blue] {
    --color-text: #FAF5F5 !important;
    --color-background-base: #0B192C !important;
    --color-background-gradient: linear-gradient(180deg, #07111E 0%, #0B192C 100%) !important;
}

/* Typography override: Make Burgundy highly prominent in light sections */
body[data-theme=light] .section__title,
body[data-theme=white] .section__title,
body[data-theme=light] .values__title,
body[data-theme=white] .values__title,
body[data-theme=light] h2,
body[data-theme=white] h2,
body[data-theme=light] h3,
body[data-theme=white] h3,
body[data-theme=light] h4,
body[data-theme=white] h4,
body[data-theme=light] .projects__title,
body[data-theme=white] .projects__title,
body[data-theme=light] .team__name,
body[data-theme=white] .team__name,
body[data-theme=light] .community__card-title,
body[data-theme=white] .community__card-title {
    color: #6B1D2F !important;
}

/* Accent lines and outlines turned to Burgundy */
.projects__line {
    background-color: #6B1D2F !important;
}
.values__outline path {
    stroke: #6B1D2F !important;
    stroke-opacity: 0.15 !important;
}
.tag__svg path {
    fill: #6B1D2F !important;
}
.header__logo {
    color: #6B1D2F !important;
}
body[data-theme=dark] .header__logo,
body[data-theme=blue] .header__logo {
    color: #FAF5F5 !important;
}

/* Buttons (Bordo background) */
.button {
    background-color: #6B1D2F !important;
    color: #FAF5F5 !important;
    border-color: #6B1D2F !important;
    transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1) !important;
}
.button:hover {
    background-color: #0B192C !important;
    border-color: #0B192C !important;
    color: #FAF5F5 !important;
}

/* Header button specific */
.header__cta .button {
    background-color: #6B1D2F !important;
    color: #FAF5F5 !important;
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

# Let's clean the head of previous overrides first to avoid duplicates
content = re.sub(r'<!-- KAA Works Premium Styling Overrides -->.*?<!-- KAA Works Premium Styling Overrides -->', '', content, flags=re.DOTALL)
# Also clean raw tags if they were left
content = re.sub(r'<style>\s*:root\s*{\s*--color-burgundy:.*?</style>', '', content, flags=re.DOTALL)

# Insert the new styles before </head>
content = content.replace("</head>", css_overrides + "</head>")

# 2. Let's make sure the Team section is correctly in place.
# Let's remove any previous Team section to avoid double inserting.
content = re.sub(r'<section id="team".*?</section>', '', content, flags=re.DOTALL)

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

# Insert Team section before contact
content = content.replace('</section><section id="contact"', f'</section>{team_section_html}<section id="contact"')

# 3. Restore the original Webflow footer layout but clean up the crowdfunding progress bar.
# Let's see: we want the footer to have social-w, raise-w (trimmed), and the contact form footer__form-w.
# We will write a premium trimmed version of the original Webflow footer:
restored_footer_html = """
<footer data-scroll-call="toggleColorTheme, Scroll" data-scroll="" data-theme="dark" data-scroll-repeat="" data-scroll-offset="75%, 0%" class="s is--footer">
    <div class="c">
        <div class="footer-w">
            <div data-scroll-offset="0%, 75%" data-scroll="" data-scroll-css-progress="" class="w-layout-grid footer">
                <!-- Social links (Original Webflow class & styling) -->
                <div class="social-w">
                    <div class="social__header">Sosyal Medya</div>
                    <a href="https://www.instagram.com/kaaworks" target="_blank" class="social__link">Instagram</a>
                    <a href="https://www.linkedin.com/company/kaaworks" target="_blank" class="social__link">LinkedIn</a>
                    <a href="https://x.com/kaaworks" target="_blank" class="social__link">X</a>
                </div>
                
                <!-- Description block (raise-w without progress bar & crowdfunding stats) -->
                <div id="w-node-c53ce099-2732-4ca4-c899-0c6f267f6591-71f5dace" class="raise-w" style="border-right: none;">
                    <p data-scroll-offset="15%" data-scroll="" data-module-mask-lines="" class="footer__desc u-text-fade u-line-reveal-anim" style="max-width: 380px;">
                        KAA Works, malzeme dürüstlüğü ve mekansal hassasiyeti esas alan, insan odaklı çağdaş mimari projeler üretir. Fikirlerinizi gerçeğe dönüştürmek için bizimle çalışın.
                    </p>
                </div>
                
                <!-- Webflow Contact Form (Original Webflow class & layout) -->
                <div id="w-node-_5be178de-31d2-d725-9afe-6732e45c6d66-71f5dace" class="w-layout-grid footer__form-w">
                    <h4>Bize Ulaşın.</h4>
                    <div class="footer__form w-form">
                        <form id="email-form" name="email-form" data-name="Email Form" method="get" class="footer__fields" data-wf-page-id="67f40e14988eff6171f5dace" data-wf-element-id="5be178de-31d2-d725-9afe-6732e45c6d6a">
                            <div class="field-w">
                                <label for="Name-2">Adınız Soyadınız</label>
                                <input class="field w-input" maxlength="256" name="Name-2" data-name="Name 2" placeholder="Adınız Soyadınız" type="text" id="Name-2" />
                            </div>
                            <div class="field-w">
                                <label for="Email-2">E-posta</label>
                                <input class="field w-input" aria-required="true" maxlength="256" name="Email-2" data-name="Email 2" placeholder="E-posta *" type="email" id="Email-2" required="" />
                            </div>
                            <div class="field-w">
                                <label for="Phone-2">Telefon</label>
                                <input class="field w-input" aria-required="true" maxlength="256" name="Phone-2" data-name="Phone 2" placeholder="Telefon *" type="tel" id="Phone-2" required="" />
                            </div>
                            <button id="w-node-_5be178de-31d2-d725-9afe-6732e45c6d77-71f5dace" data-magnetic="" class="button is--dark">
                                <input type="submit" data-wait="" class="submit-button w-button" value="" />
                                <div class="button__text">
                                    <div class="button__text-inner">Gönder</div>
                                    <svg role="img" aria-label="request contact" class="link__arrow"><use xlink:href="#symb_arrow"></use></svg>
                                </div>
                            </button>
                        </form>
                        <div class="w-form-done"><div>Teşekkürler! Mesajınız başarıyla iletildi.</div></div>
                        <div class="w-form-fail"><div>Hata! Gönderim sırasında bir sorun oluştu.</div></div>
                    </div>
                </div>
            </div>
            
            <!-- Legal links block -->
            <div data-scroll-repeat="" data-module-scramble="legal" data-scroll="" data-scroll-call="toggle,Scramble,legal" data-scramble-stagger="0.5" class="w-layout-grid footer__legal-w">
                <div>KAA Works 2026 ©</div>
                <a id="w-node-_863a9bd2-ed05-4053-8341-37e72034c0e5-2034c0e0" href="https://kaaworks.com/" class="legal__link">KAA Works Tasarım Ekibi.</a>
            </div>
        </div>
    </div>
</footer>
"""

# Let's replace any existing footer in the HTML (including our previously modified one)
content = re.sub(r'<footer.*?>.*?</footer>', restored_footer_html, content, flags=re.DOTALL)

# 4. Make sure the JS scroller helper exists
# Let's clean the previous one to avoid duplicates
content = re.sub(r'<script>\s*document\.addEventListener\(\'DOMContentLoaded\',.*?</script>', '', content, flags=re.DOTALL)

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

# Insert JS smooth scroller before </body>
content = content.replace("</body>", js_scroller + "</body>")

# Save changes
with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Redesign applied: Webflow footer form restored, crowdfunding stats removed, and Burgundy color accents amplified across all text headers!")
