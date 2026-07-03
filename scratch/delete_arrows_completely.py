with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove the arrows div element completely
idx = content.find('class="project__arrows"')
if idx != -1:
    # Find start of <div just before class="project__arrows"
    start_div = content.rfind('<div', 0, idx)
    # Find the end of this container by matching closing tags or finding section ending
    end_section = content.find('<section id="history"', idx)
    if start_div != -1 and end_section != -1:
        # Between start_div and end_section is the project__arrows container and any closing divs of projects section
        # Let's count how many </div> are before <section id="history"
        snippet = content[start_div:end_section]
        # Let's just replace the exact arrow div block
        content = content[:start_div] + "\n</div></div>" + content[end_section:]

# Also let's ensure the CSS block is applied
old_css_marker = "/* Custom Horizontal Scrollable Projects Slider"
start_css = content.find(old_css_marker)
if start_css != -1:
    end_css = content.find("</style>", start_css)
    perfect_css = """/* Custom Horizontal Scrollable Projects Slider (Zero gap void & super tidy) */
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
    gap: 2.4rem !important;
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
    margin-bottom: 1.2rem !important; /* Perfect snug gap below image */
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
    font-size: 1.65rem !important;
    font-weight: 600 !important;
    color: var(--color-text, #0B192C) !important;
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1.25 !important;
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
    content = content[:start_css] + perfect_css + "\n" + content[end_css:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Arrows completely deleted and zero gap applied.")
