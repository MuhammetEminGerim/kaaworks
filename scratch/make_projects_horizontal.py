import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Clean HTML attributes so Webflow app.js doesn't lock horizontal scrolling with allowTouchMove: false
content = content.replace('data-carousel-type="projects" data-module-carousel="" class="swiper-w slider__projects"', 'class="slider__projects"')
content = content.replace('data-carousel="container" class="projects__cl-w swiper w-dyn-list"', 'class="projects__cl-w"')
content = content.replace('role="list" class="projects__cl swiper-wrapper w-dyn-items"', 'role="list" class="projects__cl"')
content = content.replace('data-carousel="item" role="listitem" class="projects__item swiper-slide w-dyn-item"', 'role="listitem" class="projects__item"')

# 2. Add CSS for smooth horizontal slider matching user's screenshot
projects_css = """
/* Custom Horizontal Scrollable Projects Slider (matching reference screenshot) */
.slider__projects {
    width: 100% !important;
    position: relative !important;
    margin-top: 4rem !important;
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
    gap: 3.2rem !important;
    width: max-content !important;
}
.projects__item {
    flex: 0 0 36rem !important;
    width: 36rem !important;
}
@media screen and (max-width: 768px) {
    .projects__item {
        flex: 0 0 82vw !important;
        width: 82vw !important;
    }
}
.projects__card {
    display: flex !important;
    flex-direction: column !important;
    height: 100% !important;
}
.projects__visual-w {
    width: 100% !important;
    height: 48rem !important;
    overflow: hidden !important;
    position: relative !important;
    background-color: #2a2a2a !important;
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
    font-size: 2.2rem !important;
    font-weight: 500 !important;
    margin-top: 1.8rem !important;
    line-height: 1.3 !important;
}
.projects__line {
    display: none !important;
}
.projects__desc {
    font-size: 1.5rem !important;
    margin-top: 0.8rem !important;
    line-height: 1.5 !important;
    opacity: 0.8 !important;
}
.project__arrows {
    display: flex !important;
    gap: 1.6rem !important;
    margin-top: 2rem !important;
    padding-left: 5vw !important;
}
.project__arrows button {
    width: 5rem !important;
    height: 5rem !important;
    border-radius: 50% !important;
    border: 1px solid currentColor !important;
    background: transparent !important;
    color: inherit !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
}
.project__arrows button:hover {
    background: #6B1D2F !important;
    border-color: #6B1D2F !important;
    color: #FAF5F5 !important;
    transform: scale(1.08) !important;
}
"""

if "Custom Horizontal Scrollable Projects Slider" not in content:
    content = content.replace("/* Header layout locking", projects_css + "\n/* Header layout locking")

# 3. Add drag-to-scroll JS code
projects_js = """
// Custom Horizontal Drag & Button Navigation for Projects Slider
document.addEventListener('DOMContentLoaded', () => {
    const slider = document.querySelector('.projects__cl-w');
    const prevBtn = document.querySelector('.project__arrows button[data-carousel="prev"]');
    const nextBtn = document.querySelector('.project__arrows button[data-carousel="next"]');

    if (slider) {
        let isDown = false;
        let startX;
        let scrollLeft;

        slider.addEventListener('mousedown', (e) => {
            isDown = true;
            slider.classList.add('active-drag');
            startX = e.pageX - slider.offsetLeft;
            scrollLeft = slider.scrollLeft;
        });

        slider.addEventListener('mouseleave', () => {
            isDown = false;
            slider.classList.remove('active-drag');
        });

        slider.addEventListener('mouseup', () => {
            isDown = false;
            slider.classList.remove('active-drag');
        });

        slider.addEventListener('mousemove', (e) => {
            if (!isDown) return;
            e.preventDefault();
            const x = e.pageX - slider.offsetLeft;
            const walk = (x - startX) * 1.8;
            slider.scrollLeft = scrollLeft - walk;
        });

        if (prevBtn) {
            prevBtn.addEventListener('click', (e) => {
                e.preventDefault();
                slider.scrollBy({ left: -392, behavior: 'smooth' });
            });
        }
        if (nextBtn) {
            nextBtn.addEventListener('click', (e) => {
                e.preventDefault();
                slider.scrollBy({ left: 392, behavior: 'smooth' });
            });
        }
    }
});
</script>
"""

if "Custom Horizontal Drag & Button Navigation" not in content:
    content = content.replace("</script>\n\n\n\n</body>", projects_js + "\n\n</body>")
    content = content.replace("</script>\n</body>", projects_js + "\n</body>")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Converted projects section to smooth horizontal slider successfully.")
