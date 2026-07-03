with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace raise-w (crowdfunding remnant) with tidy architectural studio info block
idx_raise = content.find('class="raise-w"')
if idx_raise != -1:
    # Find the start of the tag <div ... class="raise-w">
    idx_tag_start = content.rfind('<div', 0, idx_raise)
    idx_form_w = content.find('class="w-layout-grid footer__form-w"', idx_raise)
    idx_form_tag_start = content.rfind('<div', 0, idx_form_w)
    
    if idx_tag_start != -1 and idx_form_tag_start != -1:
        new_studio_info = """<div class="footer__studio-info">
    <p class="footer__desc">Mekanın ruhunu, malzemenin dürüstlüğünü ve formun sınırlarını araştırıyoruz. Karaköy stüdyomuzda, çevreyle diyalog kuran sürdürülebilir, çağdaş ve estetik mimari tasarımlar üretiyoruz.</p>
    
    <div class="footer__contact-grid">
        <div class="footer__contact-item">
            <span class="footer__contact-label">STÜDYO ADRESİ</span>
            <span class="footer__contact-val">Kemankeş Karamustafa Paşa Mah. Mumhane Cad. No: 42<br/>Karaköy / Beyoğlu / İstanbul</span>
        </div>
        <div class="footer__contact-item">
            <span class="footer__contact-label">DOĞRUDAN İLETİŞİM</span>
            <span class="footer__contact-val">info@kaaworks.com<br/>+90 (212) 244 42 42</span>
        </div>
    </div>
</div>"""
        content = content[:idx_tag_start] + new_studio_info + content[idx_form_tag_start:]

# Update CSS for a neater, tidy, cohesive architectural footer
footer_tidy_css = """/* Ultra-Sleek & Tidy Architectural Footer Layout */
html body .s.is--footer,
footer.s.is--footer,
section.s.is--footer {
    padding-top: 5rem !important;
    padding-bottom: 2.5rem !important;
    min-height: 0 !important;
    height: auto !important;
    background-color: #151515 !important;
    color: #E0E0E0 !important;
    border-top: 1px solid rgba(255,255,255,0.06);
}
html body .s.is--footer .c,
footer.s.is--footer .c {
    padding: 0 2.4rem !important;
    max-width: 130rem !important;
    margin: 0 auto !important;
}
html body .s.is--footer .footer,
footer.s.is--footer .footer {
    display: grid !important;
    grid-template-columns: 1.1fr 1.6fr 1.4fr !important;
    column-gap: 6rem !important;
    row-gap: 4rem !important;
    width: 100% !important;
    align-items: flex-start !important;
    margin-bottom: 4.5rem !important;
}
.social-w {
    display: flex;
    flex-direction: column;
    gap: 1.4rem;
}
.social__header {
    font-size: 1.3rem;
    font-weight: 600;
    color: #6B1D2F;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.4rem;
}
.social__link {
    font-size: 1.65rem;
    color: #CCCCCC !important;
    text-decoration: none;
    transition: color 0.3s ease, transform 0.3s ease;
    display: inline-block;
}
.social__link:hover {
    color: #FFFFFF !important;
    transform: translateX(4px);
}
.footer__studio-info {
    display: flex;
    flex-direction: column;
    gap: 2.8rem;
}
.footer__desc {
    font-size: 1.6rem;
    line-height: 1.65;
    color: #AAAAAA;
    margin: 0;
}
.footer__contact-grid {
    display: grid;
    grid-template-columns: 1.2fr 1fr;
    gap: 2.5rem;
    padding-top: 2rem;
    border-top: 1px solid rgba(255,255,255,0.08);
}
.footer__contact-item {
    display: flex;
    flex-direction: column;
    gap: 0.6rem;
}
.footer__contact-label {
    font-size: 1.15rem;
    font-weight: 600;
    color: #6B1D2F;
    letter-spacing: 0.1em;
}
.footer__contact-val {
    font-size: 1.4rem;
    line-height: 1.5;
    color: #DDDDDD;
}
.footer__form-w {
    padding: 2.8rem 3rem !important;
    border-radius: 1.2rem !important;
    background: rgba(255, 255, 255, 0.035) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    box-shadow: 0 15px 35px rgba(0,0,0,0.2);
}
.footer__form-w h4 {
    font-size: 2.2rem !important;
    font-weight: 500 !important;
    color: #FFFFFF !important;
    margin-top: 0 !important;
    margin-bottom: 1.8rem !important;
}
.footer__fields {
    display: flex !important;
    flex-direction: column !important;
    gap: 1.4rem !important;
}
.field-w label {
    font-size: 1.25rem !important;
    color: #BBBBBB !important;
    margin-bottom: 0.4rem !important;
    display: block !important;
}
.field {
    height: 4.2rem !important;
    padding: 0.8rem 1.4rem !important;
    border-radius: 0.6rem !important;
    background: rgba(0,0,0,0.3) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    color: #FFFFFF !important;
    font-size: 1.4rem !important;
}
.field:focus {
    border-color: #6B1D2F !important;
}
.footer__legal-w {
    padding-top: 2.4rem !important;
    border-top: 1px solid rgba(255, 255, 255, 0.08) !important;
    font-size: 1.3rem !important;
    color: #777777 !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}
.legal__link {
    color: #AAAAAA !important;
    text-decoration: none !important;
    transition: color 0.3s ease;
}
.legal__link:hover {
    color: #FFFFFF !important;
}
@media screen and (max-width: 992px) {
    html body .s.is--footer .footer,
    footer.s.is--footer .footer {
        grid-template-columns: 1fr 1fr !important;
        column-gap: 4rem !important;
    }
    .footer__form-w {
        grid-column: span 2 !important;
    }
}
@media screen and (max-width: 768px) {
    html body .s.is--footer .footer,
    footer.s.is--footer .footer {
        grid-template-columns: 1fr !important;
        row-gap: 3.5rem !important;
    }
    .footer__form-w {
        grid-column: span 1 !important;
    }
    .footer__contact-grid {
        grid-template-columns: 1fr;
        gap: 1.8rem;
    }
    .footer__legal-w {
        flex-direction: column;
        gap: 1.2rem;
        text-align: center;
    }
}
"""

idx_css = content.find("/* Eliminate any phantom height or stretching on Footer")
if idx_css != -1:
    idx_css_end = content.find("/* Architectural Team & About Section Styles", idx_css)
    if idx_css_end != -1:
        content = content[:idx_css] + footer_tidy_css + "\n" + content[idx_css_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated footer to clean, organized architectural studio layout.")
