import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

clean_footer = """<footer data-scroll-call="toggleColorTheme, Scroll" data-scroll="" data-theme="dark" data-scroll-repeat="" data-scroll-offset="75%, 0%" class="s is--footer">
    <div class="c">
        <div class="footer-w" style="padding: 60px 0 40px 0;">
            <div class="w-layout-grid footer" style="grid-template-columns: 1fr; text-align: center; gap: 30px; justify-items: center; width: 100%;">
                
                <!-- Social Media -->
                <div class="social-w" style="align-items: center;">
                    <div class="social__header" style="margin-bottom: 15px; font-family: var(--font-heading); font-size: 1.6rem; letter-spacing: 2px; text-transform: uppercase; color: rgba(255,255,255,0.7);">Sosyal Medya</div>
                    <div style="display: flex; gap: 35px; justify-content: center;">
                        <a href="https://www.instagram.com/kaaworks" target="_blank" class="social__link" style="font-size: 1.5rem; color: #FFFFFF; text-decoration: none;">Instagram</a>
                        <a href="https://www.linkedin.com/company/kaaworks" target="_blank" class="social__link" style="font-size: 1.5rem; color: #FFFFFF; text-decoration: none;">LinkedIn</a>
                        <a href="https://x.com/kaaworks" target="_blank" class="social__link" style="font-size: 1.5rem; color: #FFFFFF; text-decoration: none;">X</a>
                    </div>
                </div>

                <!-- Architectural Stats -->
                <div class="w-layout-grid raise__stats-w" style="display: flex; justify-content: center; gap: 60px; flex-wrap: wrap; margin-top: 20px; padding-top: 30px; border-top: 1px solid rgba(255,255,255,0.1); width: 100%;">
                    <div class="raise__stats" style="text-align: center;">
                        <div class="raise__number" style="font-size: 2.6rem !important; font-weight: 600 !important; color: #FFFFFF !important;">15+</div>
                        <div class="raise__desc u-text-fade" style="font-size: 1.3rem; color: rgba(255,255,255,0.8);">Yıllık Mimari Deneyim</div>
                    </div>
                    <div class="raise__stats" style="text-align: center;">
                        <div class="raise__number" style="font-size: 2.6rem !important; font-weight: 600 !important; color: #FFFFFF !important;">120+</div>
                        <div class="raise__desc u-text-fade" style="font-size: 1.3rem; color: rgba(255,255,255,0.8);">Tamamlanan Proje</div>
                    </div>
                    <div class="raise__stats" style="text-align: center;">
                        <div class="raise__number" style="font-size: 2.6rem !important; font-weight: 600 !important; color: #FFFFFF !important;">14</div>
                        <div class="raise__desc u-text-fade" style="font-size: 1.3rem; color: rgba(255,255,255,0.8);">Uluslararası Tasarım Ödülü</div>
                    </div>
                </div>

            </div>
            
            <!-- Legal Row -->
            <div data-scroll-repeat="" data-module-scramble="legal" data-scroll="" data-scroll-call="toggle,Scramble,legal" data-scramble-stagger="0.5" class="w-layout-grid footer__legal-w" style="margin-top: 40px; border-top: 1px solid rgba(255,255,255,0.12); padding-top: 25px; display: flex; justify-content: space-between; font-size: 1.3rem; color: rgba(255,255,255,0.7); width: 100%;">
                <div>KAA Works 2026 © Tüm Hakları Saklıdır.</div>
                <a href="#hero" class="legal__link" style="color: rgba(255,255,255,0.9); text-decoration: none;">KAA Works Tasarım Atölyesi</a>
            </div>
        </div>
    </div>
</footer>"""

# Replace entire footer block cleanly
footer_pattern = r'<footer.*?</footer>'
content = re.sub(footer_pattern, clean_footer, content, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Footer cleaned of all redundant form blocks, progress bars and english text!")
