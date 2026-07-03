with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

idx_start = content.find("html body .s.is--footer,\nfooter.s.is--footer,\nsection.s.is--footer {")
if idx_start != -1:
    idx_end = content.find("/* Ensure Sergiler section fills viewport cleanly", idx_start)
    if idx_end == -1:
        idx_end = content.find("/* Architectural What We Do", idx_start)
    if idx_end == -1:
        idx_end = content.find("/* KAA Works Studio Team Section", idx_start)
    if idx_end == -1:
        # Just find end of footer grid rule
        idx_grid = content.find("max-width: 128rem !important;", idx_start)
        idx_end = content.find("}", idx_grid) + 1

    burgundy_footer_css = """html body .s.is--footer,
footer.s.is--footer,
section.s.is--footer {
    padding-top: 5rem !important;
    padding-bottom: 3rem !important;
    min-height: 0 !important;
    height: max-content !important;
    max-height: none !important;
    background-color: #6B1D2F !important;
    color: #FFFFFF !important;
}
html body .s.is--footer .c,
footer.s.is--footer .c {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    min-height: 0 !important;
    height: max-content !important;
}
html body .s.is--footer .footer-w,
footer.s.is--footer .footer-w {
    grid-row-gap: 1.5rem !important;
    row-gap: 1.5rem !important;
    gap: 1.5rem !important;
    margin: 0 !important;
    padding: 0 !important;
    min-height: 0 !important;
    height: max-content !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: flex-start !important;
}
html body .s.is--footer .footer,
footer.s.is--footer .footer {
    display: grid !important;
    grid-template-columns: 14rem 1fr 42rem !important;
    grid-column-gap: 3.5rem !important;
    grid-row-gap: 0 !important;
    width: 100% !important;
    max-width: 128rem !important;
    margin: 0 auto !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
}
html body .s.is--footer .social__header,
footer.s.is--footer .social__header {
    color: rgba(255, 255, 255, 0.65) !important;
    font-weight: 600 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}
html body .s.is--footer .social__link,
footer.s.is--footer .social__link {
    color: #FFFFFF !important;
    opacity: 0.9 !important;
    transition: opacity 0.3s ease !important;
}
html body .s.is--footer .social__link:hover,
footer.s.is--footer .social__link:hover {
    opacity: 1 !important;
}
html body .s.is--footer .footer__desc,
footer.s.is--footer .footer__desc {
    color: rgba(255, 255, 255, 0.92) !important;
}
html body .s.is--footer .raise__number,
footer.s.is--footer .raise__number {
    color: #FFFFFF !important;
}
html body .s.is--footer .raise__desc,
footer.s.is--footer .raise__desc {
    color: rgba(255, 255, 255, 0.75) !important;
}
html body .s.is--footer .footer__form-w,
footer.s.is--footer .footer__form-w {
    background: rgba(0, 0, 0, 0.18) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
}
html body .s.is--footer .footer__form-w h4,
footer.s.is--footer .footer__form-w h4 {
    color: #FFFFFF !important;
}
html body .s.is--footer .field,
footer.s.is--footer .field {
    background: rgba(255, 255, 255, 0.12) !important;
    border: 1px solid rgba(255, 255, 255, 0.28) !important;
    color: #FFFFFF !important;
}
html body .s.is--footer .field::placeholder,
footer.s.is--footer .field::placeholder {
    color: rgba(255, 255, 255, 0.7) !important;
}
html body .s.is--footer .button.is--dark,
footer.s.is--footer .button.is--dark {
    background-color: #1B1B1B !important;
    color: #FFFFFF !important;
}
html body .s.is--footer .footer__legal-w,
footer.s.is--footer .footer__legal-w {
    color: rgba(255, 255, 255, 0.7) !important;
    border-top: 1px solid rgba(255, 255, 255, 0.15) !important;
    padding-top: 1.5rem !important;
}
html body .s.is--footer .legal__link,
footer.s.is--footer .legal__link {
    color: rgba(255, 255, 255, 0.9) !important;
}
"""
    content = content[:idx_start] + burgundy_footer_css + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied burgundy footer color successfully.")
