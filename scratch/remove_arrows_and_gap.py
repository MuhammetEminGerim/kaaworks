import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove the entire project__arrows element completely from HTML
# Look for <div data-carousel="controls" class="project__arrows">...</div>
arrows_pattern = r'<div[^>]*class="project__arrows"[^>]*>.*?</div>\s*</div>'
# Let's do a precise string/regex removal or string search
start_arrows = content.find('<div data-carousel="controls" class="project__arrows">')
if start_arrows != -1:
    # Find the closing tag of this div
    end_arrows = content.find('</button></div>', start_arrows)
    if end_arrows != -1:
        content = content[:start_arrows] + content[end_arrows + len('</button></div>'):]

# 2. Override all Webflow grid-row-gap on .projects__card and make typography ultra-neat
old_css_marker = "/* Custom Horizontal Scrollable Projects Slider (Ultra neat & modern reference layout) */"

perfect_projects_css = """/* Custom Horizontal Scrollable Projects Slider (Ultra neat & compact layout without gap voids) */
.slider__projects {
    width: 100% !important;
    position: relative !important;
    margin-top: 3.2rem !important;
    overflow: visible !important;
}
.projects__cl-w {
    width: 100% !important;
    overflow-x: auto !important;
    overflow-y: hidden !important;
    scroll-behavior: smooth;
    cursor: grab !important;
    user-select: none !important;
    -webkit-overflow-scrolling: touch !important;
    scrollbar-width: none !important;
    -ms-overflow-style: none !important;
    padding-bottom: 3rem !important;
    padding-left: 5vw !important;
    padding-right: 5vw !important;
}
.projects__cl-w::-webkit-scrollbar {
    display: none !important;
}
.projects__cl-w.active-drag {
    cursor: grabbing !important;
    scroll-behavior: auto !important;
}
.projects__cl {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    gap: 2.6rem !important;
    width: max-content !important;
}
.projects__item {
    flex: 0 0 29rem !important;
    width: 29rem !important;
}
@media screen and (max-width: 768px) {
    .projects__item {
        flex: 0 0 80vw !important;
        width: 80vw !important;
    }
}
/* Completely kill Webflow grid-row-gap: 2.4rem void between photo, title, and desc */
.projects__card {
    display: flex !important;
    flex-direction: column !important;
    gap: 0 !important;
    row-gap: 0 !important;
    grid-row-gap: 0 !important;
    height: 100% !important;
}
.projects__visual-w {
    width: 100% !important;
    height: 37rem !important;
    overflow: hidden !important;
    position: relative !important;
    background-color: #2a2a2a !important;
    border-radius: 1rem !important;
    margin-bottom: 1.4rem !important; /* Perfect snug gap below image */
}
.projects__visual {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    transition: transform 0.6s cubic-bezier(0.25, 1, 0.5, 1) !important;
    pointer-events: none !important;
}
.projects__card:hover .projects__visual {
    transform: scale(1.05) !important;
}
.projects__title {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.7rem !important;
    font-weight: 600 !important;
    color: var(--color-text, #0B192C) !important;
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1.3 !important;
    letter-spacing: -0.015em !important;
}
.projects__line {
    display: none !important;
    margin: 0 !important;
    padding: 0 !important;
    height: 0 !important;
}
.projects__desc {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.35rem !important;
    color: var(--color-gray, #666) !important;
    margin: 0.5rem 0 0 0 !important;
    padding: 0 !important;
    line-height: 1.45 !important;
    font-weight: 400 !important;
    opacity: 0.9 !important;
}
"""

if old_css_marker in content:
    start_idx = content.find(old_css_marker)
    end_idx = content.find("</style>", start_idx)
    content = content[:start_idx] + perfect_projects_css + "\n" + content[end_idx:]
elif "/* Custom Horizontal Scrollable Projects Slider" in content:
    start_idx = content.find("/* Custom Horizontal Scrollable Projects Slider")
    end_idx = content.find("</style>", start_idx)
    content = content[:start_idx] + perfect_projects_css + "\n" + content[end_idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated projects layout with zero gap void and removed arrows completely.")
