import re

html_path = r"c:\Users\emin\Desktop\serat\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Adapted Original Webflow Footer (without progress bar /stats & contact form hidden via CSS)
restored_footer_adapted = """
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
                
                <!-- Description block (raise-w - we hide stats in CSS) -->
                <div id="w-node-c53ce099-2732-4ca4-c899-0c6f267f6591-71f5dace" class="raise-w">
                    <p data-scroll-offset="15%" data-scroll="" data-module-mask-lines="" class="footer__desc u-text-fade u-line-reveal-anim">
                        KAA Works, malzeme dürüstlüğü ve mekansal hassasiyeti esas alan, çevreyle diyalog kuran çağdaş mimari tasarımlar üretir.
                    </p>
                    <svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 451 4" fill="none" class="raise__progress-w"><g clip-path="url(#clip0_3001_300)"><rect width="112" height="4" fill="currentColor" class="raise__progress"></rect><rect x="0" width="100%" height="4" fill="#D9D9D9" fill-opacity="0.4"></rect></g></svg>
                    <div class="w-layout-grid raise__stats-w">
                        <div class="raise__stats"><div data-module-money="" class="raise__number">£7.000.000,00</div><div class="raise__desc u-text-fade">Raised of £25,00M</div></div>
                    </div>
                </div>
                
                <!-- Contact Form (We hide this via CSS to reduce height) -->
                <div id="w-node-_5be178de-31d2-d725-9afe-6732e45c6d66-71f5dace" class="w-layout-grid footer__form-w">
                    <h4>Bize Ulaşın.</h4>
                    <div class="footer__form w-form">
                        <form id="email-form" name="email-form" data-name="Email Form" method="get" class="footer__fields" data-wf-page-id="67f40e14988eff6171f5dace" data-wf-element-id="5be178de-31d2-d725-9afe-6732e45c6d6a">
                            <input class="field w-input" maxlength="256" name="Name-2" data-name="Name 2" placeholder="Name" type="text" id="Name-2"/>
                        </form>
                    </div>
                </div>
            </div>
            
            <!-- Legal links block (Original Webflow class & styling) -->
            <div data-scroll-repeat="" data-module-scramble="legal" data-scroll="" data-scroll-call="toggle,Scramble,legal" data-scramble-stagger="0.5" class="w-layout-grid footer__legal-w">
                <div>KAA Works 2026 ©</div>
                <a id="w-node-_863a9bd2-ed05-4053-8341-37e72034c0e5-2034c0e0" href="https://kaaworks.com/" class="legal__link">KAA Works Tasarım Atölyesi.</a>
            </div>
        </div>
    </div>
</footer>
"""

# Replace any existing footer in the HTML
content = re.sub(r'<footer.*?>.*?</footer>', restored_footer_adapted, content, flags=re.DOTALL)

# 2. Add the CSS rules to hide form/stats and squeeze paddings in our head overrides.
# Let's inspect where our overrides block is, and replace it with a comprehensive one that has these rules.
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

/* Compact Footer Layout Restoration overrides */
.s.is--footer {
    padding-top: 3.5rem !important;
    padding-bottom: 2.5rem !important;
    min-height: auto !important;
    height: auto !important;
}
.footer-w {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    min-height: auto !important;
}
.w-layout-grid.footer {
    grid-template-columns: 1fr 1.8fr !important; /* Only social-w and raise-w */
    gap: 4rem !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    row-gap: 2rem !important;
}

/* Hide redundant and confusing parts */
.footer__form-w {
    display: none !important;
}
.raise__progress-w, .raise__stats-w {
    display: none !important;
}

.footer__legal-w {
    margin-top: 2.5rem !important;
    padding-top: 1.5rem !important;
}

@media (max-width: 991px) {
    .team__grid {
        grid-template-columns: repeat(2, 1fr) !important;
    }
    .w-layout-grid.footer {
        grid-template-columns: 1fr !important;
        gap: 2rem !important;
    }
}
@media (max-width: 479px) {
    .team__grid {
        grid-template-columns: 1fr !important;
    }
}
</style>
"""

# Let's clean any previous custom overrides first
content = re.sub(r'<!-- KAA Works Premium Styling Overrides -->.*?<!-- KAA Works Premium Styling Overrides -->', '', content, flags=re.DOTALL)
content = re.sub(r'<style>\s*:root\s*{\s*--color-burgundy:.*?</style>', '', content, flags=re.DOTALL)

# Insert the new styles before </head>
content = content.replace("</head>", css_overrides + "</head>")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Footer restored to Webflow elements & layout with form hidden via CSS, solving container height computation and white gap issues!")
