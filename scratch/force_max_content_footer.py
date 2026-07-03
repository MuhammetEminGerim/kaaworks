with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

absolute_snug_css = """/* 10/10 Snug Compact Footer & CTA Fix */
/* Fix massive 100vw height on Get in Touch section above footer */
html body .s.is--cta,
section.s.is--cta {
    height: auto !important;
    min-height: 0 !important;
    padding-top: 5rem !important;
    padding-bottom: 5rem !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
}
.cta__overlay {
    display: none !important;
}

/* Eliminate any height stretching on Footer */
html body .s.is--footer,
footer.s.is--footer,
section.s.is--footer {
    padding-top: 2rem !important;
    padding-bottom: 1.2rem !important;
    min-height: 0 !important;
    height: max-content !important;
    max-height: none !important;
    background-color: #1b1b1b !important;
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
    grid-template-columns: 15rem 1fr 44rem !important;
    grid-column-gap: 4rem !important;
    grid-row-gap: 0 !important;
    width: 100% !important;
    max-width: 128rem !important;
    align-items: start !important;
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
    min-height: 0 !important;
    height: max-content !important;
}
#w-node-_5be178de-31d2-d725-9afe-6732e45c6d66-71f5dace {
    grid-area: auto !important;
    grid-column: span 1 !important;
    grid-row: span 1 !important;
    width: 100% !important;
}
#w-node-c53ce099-2732-4ca4-c899-0c6f267f6591-71f5dace {
    place-self: start start !important;
    width: 100% !important;
}
.social-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 0.5rem !important;
}
.social__header {
    font-size: 1.15rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    opacity: 0.5 !important;
    margin-bottom: 0.2rem !important;
}
.social__link {
    font-size: 1.45rem !important;
    transition: opacity 0.3s ease !important;
}
.social__link:hover {
    opacity: 0.7 !important;
}
.raise-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 0.8rem !important;
}
.footer__desc {
    font-size: 1.3rem !important;
    line-height: 1.4 !important;
    opacity: 0.85 !important;
    max-width: 46rem !important;
    margin: 0 !important;
}
.raise__progress-w {
    margin-top: 0.2rem !important;
    margin-bottom: 0.2rem !important;
}
.raise__stats-w {
    grid-column-gap: 2.5rem !important;
    grid-row-gap: 0.5rem !important;
    margin-top: 0.2rem !important;
}
.raise__number {
    font-size: 1.65rem !important;
    font-weight: 600 !important;
}
.raise__desc {
    font-size: 1.1rem !important;
    opacity: 0.6 !important;
}
.footer__form-w {
    padding: 1.4rem 1.8rem !important;
    border-radius: 0.8rem !important;
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
}
.footer__form-w h4 {
    font-size: 1.55rem !important;
    margin-bottom: 0.8rem !important;
    margin-top: 0 !important;
}
.footer__fields {
    grid-column-gap: 1rem !important;
    grid-row-gap: 0.8rem !important;
}
.field {
    height: 2.4rem !important;
    padding-bottom: 0.4rem !important;
}
.footer__legal-w {
    padding-top: 1.2rem !important;
    border-top: 1px solid rgba(255, 255, 255, 0.1) !important;
    font-size: 1.15rem !important;
    opacity: 0.75 !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}
@media screen and (max-width: 992px) {
    html body .s.is--footer .footer,
    footer.s.is--footer .footer {
        grid-template-columns: 1fr 1fr !important;
    }
    #w-node-_5be178de-31d2-d725-9afe-6732e45c6d66-71f5dace {
        grid-column: span 2 !important;
    }
}
@media screen and (max-width: 768px) {
    html body .s.is--footer .footer,
    footer.s.is--footer .footer {
        grid-template-columns: 1fr !important;
        grid-row-gap: 2rem !important;
    }
    #w-node-_5be178de-31d2-d725-9afe-6732e45c6d66-71f5dace {
        grid-column: span 1 !important;
    }
}
"""

start_idx = content.find("/* 10/10 Razor-Sharp")
if start_idx == -1:
    start_idx = content.find("/* 10/10 Ultra-Compact")
if start_idx != -1:
    end_idx = content.find("/* Background morphing theme configs */", start_idx)
    content = content[:start_idx] + absolute_snug_css + "\n" + content[end_idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied height: max-content and fixed cta 100vw height.")
