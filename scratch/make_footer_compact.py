with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

footer_compact_css = """/* 10/10 Compact & Sleek Architectural Studio Footer */
.s.is--footer {
    padding-top: 5rem !important;
    padding-bottom: 2.4rem !important;
    background-color: #1b1b1b !important;
}
.footer-w {
    grid-row-gap: 4.5rem !important;
    gap: 4.5rem !important;
}
.footer {
    grid-column-gap: 6rem !important;
    grid-row-gap: 3.5rem !important;
    max-width: 120rem !important;
    align-items: start !important;
}
.social-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 1.2rem !important;
}
.social__header {
    font-size: 1.4rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    opacity: 0.5 !important;
    margin-bottom: 0.4rem !important;
}
.social__link {
    font-size: 1.8rem !important;
    transition: opacity 0.3s ease !important;
}
.social__link:hover {
    opacity: 0.7 !important;
}
.raise-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 2rem !important;
}
.footer__desc {
    font-size: 1.45rem !important;
    line-height: 1.5 !important;
    opacity: 0.85 !important;
    max-width: 48rem !important;
}
.raise__progress-w {
    margin-top: 0.5rem !important;
    margin-bottom: 0.5rem !important;
}
.raise__stats-w {
    grid-column-gap: 3rem !important;
    grid-row-gap: 1.5rem !important;
}
.raise__number {
    font-size: 2.2rem !important;
    font-weight: 600 !important;
}
.raise__desc {
    font-size: 1.25rem !important;
    opacity: 0.6 !important;
}
.footer__form-w {
    padding: 2.4rem 2.8rem !important;
    border-radius: 1.2rem !important;
    background: rgba(255, 255, 255, 0.025) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 0 1rem 3rem rgba(0, 0, 0, 0.2) !important;
}
.footer__form-w h4 {
    font-size: 2.2rem !important;
    margin-bottom: 1.6rem !important;
}
.footer__fields {
    grid-column-gap: 1.6rem !important;
    grid-row-gap: 1.6rem !important;
}
.footer__legal-w {
    padding-top: 2.4rem !important;
    border-top: 1px solid rgba(255, 255, 255, 0.1) !important;
    font-size: 1.3rem !important;
    opacity: 0.75 !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}
@media screen and (max-width: 768px) {
    .footer {
        grid-template-columns: 1fr !important;
        grid-row-gap: 3.5rem !important;
    }
    .footer-w {
        gap: 3.5rem !important;
    }
    .s.is--footer {
        padding-top: 4rem !important;
    }
}
"""

if "10/10 Compact & Sleek Architectural Studio Footer" not in content:
    content = content.replace("/* Background morphing theme configs */", footer_compact_css + "\n/* Background morphing theme configs */")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied 10/10 compact footer styles.")
