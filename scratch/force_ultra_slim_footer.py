with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update CSS with ultra-slim padding and margins
ultra_slim_css = """/* 10/10 Ultra-Slim Razor Footer & Scroll Refresh */
html body .s.is--cta,
section.s.is--cta {
    height: auto !important;
    min-height: 0 !important;
    padding-top: 4rem !important;
    padding-bottom: 4rem !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
}
.cta__overlay {
    display: none !important;
}

/* Eliminate any phantom height or stretching on Footer */
html body .s.is--footer,
footer.s.is--footer,
section.s.is--footer {
    padding-top: 1.5rem !important;
    padding-bottom: 0.8rem !important;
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
    grid-row-gap: 1.2rem !important;
    row-gap: 1.2rem !important;
    gap: 1.2rem !important;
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
    gap: 0.4rem !important;
}
.social__header {
    font-size: 1.1rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    opacity: 0.5 !important;
    margin-bottom: 0.1rem !important;
}
.social__link {
    font-size: 1.4rem !important;
    transition: opacity 0.3s ease !important;
}
.social__link:hover {
    opacity: 0.7 !important;
}
.raise-w {
    display: flex !important;
    flex-direction: column !important;
    gap: 0.6rem !important;
}
.footer__desc {
    font-size: 1.25rem !important;
    line-height: 1.35 !important;
    opacity: 0.85 !important;
    max-width: 46rem !important;
    margin: 0 !important;
}
.raise__progress-w {
    margin-top: 0.1rem !important;
    margin-bottom: 0.1rem !important;
}
.raise__stats-w {
    grid-column-gap: 2rem !important;
    grid-row-gap: 0.5rem !important;
    margin-top: 0.1rem !important;
}
.raise__number {
    font-size: 1.55rem !important;
    font-weight: 600 !important;
}
.raise__desc {
    font-size: 1.05rem !important;
    opacity: 0.6 !important;
}
.footer__form-w {
    padding: 1.2rem 1.6rem !important;
    border-radius: 0.8rem !important;
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
}
.footer__form-w h4 {
    font-size: 1.45rem !important;
    margin-bottom: 0.6rem !important;
    margin-top: 0 !important;
}
.footer__fields {
    grid-column-gap: 0.8rem !important;
    grid-row-gap: 0.6rem !important;
}
.field {
    height: 2.3rem !important;
    padding-bottom: 0.3rem !important;
}
.footer__legal-w {
    padding-top: 1rem !important;
    border-top: 1px solid rgba(255, 255, 255, 0.1) !important;
    font-size: 1.1rem !important;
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

start_idx = content.find("/* 10/10 Snug")
if start_idx == -1:
    start_idx = content.find("/* 10/10 Razor")
if start_idx != -1:
    end_idx = content.find("/* Background morphing theme configs */", start_idx)
    content = content[:start_idx] + ultra_slim_css + "\n" + content[end_idx:]

# Update inline styles on footer and footer-w to match ultra-slim values
old_f_style = 'style="padding-top: 2.5rem !important; padding-bottom: 1.5rem !important; min-height: auto !important; height: auto !important;"'
new_f_style = 'style="padding-top: 1.5rem !important; padding-bottom: 0.8rem !important; min-height: auto !important; height: max-content !important;"'
content = content.replace(old_f_style, new_f_style)

old_fw_style = 'style="gap: 2rem !important; row-gap: 2rem !important; min-height: auto !important; height: auto !important;"'
new_fw_style = 'style="gap: 1.2rem !important; row-gap: 1.2rem !important; min-height: auto !important; height: max-content !important;"'
content = content.replace(old_fw_style, new_fw_style)

# Add scroll refresh script so LocomotiveScroll recalculates exact height without phantom bottom space
scroll_refresh_script = """
// Force LocomotiveScroll / Lenis / ScrollTrigger to update heights after our slim footer applies
window.addEventListener('load', () => {
    [500, 1000, 2000].forEach(delay => {
        setTimeout(() => {
            window.dispatchEvent(new Event('resize'));
            if (window.locomotiveScroll) window.locomotiveScroll.update();
            if (window.lenis) window.lenis.resize();
            if (window.ScrollTrigger) window.ScrollTrigger.refresh();
        }, delay);
    });
});
</script>
</body></html>"""

if "// Force LocomotiveScroll" not in content:
    content = content.replace("</body></html>", scroll_refresh_script)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied ultra-slim razor footer and scroll refresh script.")
