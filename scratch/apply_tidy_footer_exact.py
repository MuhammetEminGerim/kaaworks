with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

idx_start = content.find("html body .s.is--footer,\nfooter.s.is--footer,")
if idx_start != -1:
    idx_comm = content.rfind("/*", 0, idx_start)
    idx_end = content.find("/* Ensure Sergiler section fills viewport cleanly", idx_start)
    if idx_end == -1:
        idx_end = content.find("/* Architectural What We Do", idx_start)
    
    if idx_comm != -1 and idx_end != -1:
        footer_tidy_css = """/* Ultra-Sleek & Tidy Architectural Footer Layout */
html body .s.is--footer,
footer.s.is--footer,
section.s.is--footer {
    padding-top: 6rem !important;
    padding-bottom: 3.5rem !important;
    min-height: 0 !important;
    height: auto !important;
    background-color: #131313 !important;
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
    grid-template-columns: 1fr 1.6fr 1.3fr !important;
    column-gap: 6rem !important;
    row-gap: 4rem !important;
    width: 100% !important;
    align-items: flex-start !important;
    margin-bottom: 5rem !important;
}
.social-w {
    display: flex;
    flex-direction: column;
    gap: 1.4rem;
}
.social__header {
    font-size: 1.35rem;
    font-weight: 600;
    color: #6B1D2F;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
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
    gap: 3rem;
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
    gap: 2.8rem;
    padding-top: 2.2rem;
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
    line-height: 1.55;
    color: #DDDDDD;
}
.footer__form-w {
    padding: 3rem 3.2rem !important;
    border-radius: 1.2rem !important;
    background: rgba(255, 255, 255, 0.035) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    box-shadow: 0 15px 35px rgba(0,0,0,0.25);
}
.footer__form-w h4 {
    font-size: 2.2rem !important;
    font-weight: 500 !important;
    color: #FFFFFF !important;
    margin-top: 0 !important;
    margin-bottom: 2rem !important;
}
.footer__fields {
    display: flex !important;
    flex-direction: column !important;
    gap: 1.5rem !important;
}
.field-w label {
    font-size: 1.25rem !important;
    color: #BBBBBB !important;
    margin-bottom: 0.5rem !important;
    display: block !important;
}
.field {
    height: 4.4rem !important;
    padding: 0.8rem 1.4rem !important;
    border-radius: 0.6rem !important;
    background: rgba(0,0,0,0.35) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    color: #FFFFFF !important;
    font-size: 1.4rem !important;
}
.field:focus {
    border-color: #6B1D2F !important;
}
.footer__legal-w {
    padding-top: 2.6rem !important;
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
        content = content[:idx_comm] + footer_tidy_css + "\n" + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied final tidy footer CSS block precisely.")
