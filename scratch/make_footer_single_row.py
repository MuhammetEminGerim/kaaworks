with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

super_compact_footer = """/* 10/10 Ultra-Compact Single-Row Horizontal Footer */
.s.is--footer {
    padding-top: 3.5rem !important;
    padding-bottom: 2rem !important;
    background-color: #1b1b1b !important;
}
.footer-w {
    grid-row-gap: 3rem !important;
    gap: 3rem !important;
}
/* Force 3 horizontal columns on desktop so Social, Info/Stats, and Form sit side-by-side in 1 row! */
.footer {
    grid-template-columns: 0.8fr 1.6fr 1.8fr !important;
    grid-column-gap: 4rem !important;
    grid-row-gap: 2rem !important;
    max-width: 124rem !important;
    align-items: start !important;
}
.social-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 1rem !important;
}
.social__header {
    font-size: 1.3rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    opacity: 0.5 !important;
    margin-bottom: 0.2rem !important;
}
.social__link {
    font-size: 1.6rem !important;
    transition: opacity 0.3s ease !important;
}
.social__link:hover {
    opacity: 0.7 !important;
}
.raise-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 1.4rem !important;
}
.footer__desc {
    font-size: 1.35rem !important;
    line-height: 1.45 !important;
    opacity: 0.85 !important;
    max-width: 44rem !important;
    margin: 0 !important;
}
.raise__progress-w {
    margin-top: 0.2rem !important;
    margin-bottom: 0.2rem !important;
}
.raise__stats-w {
    grid-column-gap: 2rem !important;
    grid-row-gap: 1rem !important;
    margin-top: 0.5rem !important;
}
.raise__number {
    font-size: 1.8rem !important;
    font-weight: 600 !important;
}
.raise__desc {
    font-size: 1.2rem !important;
    opacity: 0.6 !important;
}
.footer__form-w {
    padding: 2rem 2.4rem !important;
    border-radius: 1rem !important;
    background: rgba(255, 255, 255, 0.025) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 0 0.5rem 2rem rgba(0, 0, 0, 0.15) !important;
}
.footer__form-w h4 {
    font-size: 1.8rem !important;
    margin-bottom: 1.2rem !important;
    margin-top: 0 !important;
}
.footer__fields {
    grid-column-gap: 1.2rem !important;
    grid-row-gap: 1.2rem !important;
}
.footer__legal-w {
    padding-top: 2rem !important;
    border-top: 1px solid rgba(255, 255, 255, 0.1) !important;
    font-size: 1.25rem !important;
    opacity: 0.75 !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}
@media screen and (max-width: 992px) {
    .footer {
        grid-template-columns: 1fr 1fr !important;
    }
}
@media screen and (max-width: 768px) {
    .footer {
        grid-template-columns: 1fr !important;
        grid-row-gap: 3rem !important;
    }
    .footer-w {
        gap: 3rem !important;
    }
    .s.is--footer {
        padding-top: 3rem !important;
    }
}
"""

# Replace the previous 10/10 CSS block with this ultra-compact single-row block
start_idx = content.find("/* 10/10 Compact & Sleek")
if start_idx != -1:
    end_idx = content.find("/* Background morphing theme configs */", start_idx)
    content = content[:start_idx] + super_compact_footer + "\n" + content[end_idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied single-row 3-column ultra-compact footer layout.")
