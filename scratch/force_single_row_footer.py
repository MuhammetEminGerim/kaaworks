with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

perfect_footer_css = """/* 10/10 Ultra-Compact True Single-Row Horizontal Footer */
.s.is--footer {
    padding-top: 3rem !important;
    padding-bottom: 1.6rem !important;
    background-color: #1b1b1b !important;
}
.footer-w {
    grid-row-gap: 2.5rem !important;
    gap: 2.5rem !important;
}
/* Force exact 3-column layout on desktop */
.footer {
    display: grid !important;
    grid-template-columns: 16rem 1fr 48rem !important;
    grid-column-gap: 5rem !important;
    grid-row-gap: 0 !important;
    width: 100% !important;
    max-width: 130rem !important;
    align-items: start !important;
}
/* Override Webflow's span 2 that pushed form box to second row! */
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
    gap: 0.8rem !important;
}
.social__header {
    font-size: 1.25rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    opacity: 0.5 !important;
    margin-bottom: 0.2rem !important;
}
.social__link {
    font-size: 1.55rem !important;
    transition: opacity 0.3s ease !important;
}
.social__link:hover {
    opacity: 0.7 !important;
}
.raise-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 1.2rem !important;
}
.footer__desc {
    font-size: 1.35rem !important;
    line-height: 1.45 !important;
    opacity: 0.85 !important;
    max-width: 46rem !important;
    margin: 0 !important;
}
.raise__progress-w {
    margin-top: 0.2rem !important;
    margin-bottom: 0.2rem !important;
}
.raise__stats-w {
    grid-column-gap: 2rem !important;
    grid-row-gap: 1rem !important;
    margin-top: 0.2rem !important;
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
    padding: 1.8rem 2.2rem !important;
    border-radius: 1rem !important;
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 0 0.5rem 2rem rgba(0, 0, 0, 0.15) !important;
}
.footer__form-w h4 {
    font-size: 1.7rem !important;
    margin-bottom: 1.2rem !important;
    margin-top: 0 !important;
}
.footer__fields {
    grid-column-gap: 1.2rem !important;
    grid-row-gap: 1.2rem !important;
}
.footer__legal-w {
    padding-top: 1.6rem !important;
    border-top: 1px solid rgba(255, 255, 255, 0.1) !important;
    font-size: 1.2rem !important;
    opacity: 0.75 !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}
@media screen and (max-width: 992px) {
    .footer {
        grid-template-columns: 1fr 1fr !important;
    }
    #w-node-_5be178de-31d2-d725-9afe-6732e45c6d66-71f5dace {
        grid-column: span 2 !important;
    }
}
@media screen and (max-width: 768px) {
    .footer {
        grid-template-columns: 1fr !important;
        grid-row-gap: 2.5rem !important;
    }
    #w-node-_5be178de-31d2-d725-9afe-6732e45c6d66-71f5dace {
        grid-column: span 1 !important;
    }
    .footer-w {
        gap: 2.5rem !important;
    }
    .s.is--footer {
        padding-top: 2.5rem !important;
    }
}
"""

start_idx = content.find("/* 10/10 Ultra-Compact Single-Row Horizontal Footer")
if start_idx == -1:
    start_idx = content.find("/* 10/10 Compact")
if start_idx != -1:
    end_idx = content.find("/* Background morphing theme configs */", start_idx)
    content = content[:start_idx] + perfect_footer_css + "\n" + content[end_idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Overrode Webflow w-node span 2 and applied true single row layout.")
