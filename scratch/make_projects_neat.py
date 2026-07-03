import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Clean up arrow buttons so Webflow/Swiper classes don't stretch or overlap them into vertical ovals
content = content.replace('<button data-carousel="prev" class="history__arrow-w swiper-button-prev">', '<button data-carousel="prev" class="clean-arrow-btn" aria-label="Previous Project">')
content = content.replace('<button data-carousel="next" class="history__arrow-w swiper-button-next">', '<button data-carousel="next" class="clean-arrow-btn" aria-label="Next Project">')

# 2. Update CSS for ultra-neat ("daha derli toplu") reference-inspired layout
old_css_marker = "/* Custom Horizontal Scrollable Projects Slider (matching reference screenshot) */"

neat_projects_css = """/* Custom Horizontal Scrollable Projects Slider (Ultra neat & modern reference layout) */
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
    padding-bottom: 2rem !important;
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
.projects__card {
    display: flex !important;
    flex-direction: column !important;
    height: 100% !important;
}
.projects__visual-w {
    width: 100% !important;
    height: 37rem !important;
    overflow: hidden !important;
    position: relative !important;
    background-color: #2a2a2a !important;
    border-radius: 1rem !important;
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
    margin-top: 1.4rem !important;
    line-height: 1.3 !important;
    letter-spacing: -0.01em !important;
}
.projects__line {
    display: none !important;
}
.projects__desc {
    font-family: Inter, system-ui, -apple-system, sans-serif !important;
    font-size: 1.35rem !important;
    color: var(--color-gray, #666) !important;
    margin-top: 0.5rem !important;
    line-height: 1.45 !important;
    font-weight: 400 !important;
    opacity: 0.9 !important;
}

/* Navigation arrows: clean, round, non-overlapping */
.project__arrows {
    display: flex !important;
    gap: 1.2rem !important;
    margin-top: 2.4rem !important;
    padding-left: 5vw !important;
}
.clean-arrow-btn {
    width: 4.4rem !important;
    height: 4.4rem !important;
    border-radius: 50% !important;
    border: 1px solid rgba(107, 29, 47, 0.4) !important;
    background: transparent !important;
    color: var(--color-burgundy, #6B1D2F) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    cursor: pointer !important;
    transition: all 0.3s cubic-bezier(0.25, 1, 0.5, 1) !important;
    padding: 0 !important;
    position: static !important;
    transform: none !important;
    margin: 0 !important;
}
.clean-arrow-btn svg {
    width: 1.4rem !important;
    height: 1.4rem !important;
}
.clean-arrow-btn:hover {
    background: var(--color-burgundy, #6B1D2F) !important;
    border-color: var(--color-burgundy, #6B1D2F) !important;
    color: #FAF5F5 !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 0.5rem 1rem rgba(107, 29, 47, 0.25) !important;
}
"""

if old_css_marker in content:
    # Replace old project slider css block up to </style>
    start_idx = content.find(old_css_marker)
    end_idx = content.find("</style>", start_idx)
    content = content[:start_idx] + neat_projects_css + "\n" + content[end_idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated projects layout to be ultra-neat and fixed arrow buttons.")
