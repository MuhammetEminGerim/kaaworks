with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Swiper trap in head if not already present
swiper_trap = """<script>
(function() {
    Object.defineProperty(Element.prototype, 'swiper', {
        set: function(val) {
            this.__swiper = val;
            if (val) {
                if (val.params) {
                    val.params.allowTouchMove = true;
                    val.params.simulateTouch = true;
                    val.params.grabCursor = true;
                }
                val.allowTouchMove = true;
            }
        },
        get: function() {
            return this.__swiper;
        },
        configurable: true
    });
})();
</script>"""

if "Object.defineProperty(Element.prototype, 'swiper'" not in content:
    content = content.replace("Object.defineProperty(Object.prototype, 'locomotiveScroll'", swiper_trap + "\n    Object.defineProperty(Object.prototype, 'locomotiveScroll'", 1)

# 2. Add navigation arrows right after the projects slider list if not present
arrows_html = """</div></div>
<div data-scroll="" data-carousel="controls" class="projects__arrows history__arrows" style="display: flex; justify-content: center; gap: 1.5rem; margin-top: 2.5rem; z-index: 10; position: relative;">
  <button data-carousel="prev" class="projects__arrow-prev history__arrow-w swiper-button-prev" aria-label="Önceki Proje" style="position: static; margin: 0; width: 4.5rem; height: 4.5rem; border-radius: 50%; background: #fff; border: 1px solid rgba(0,0,0,0.15); cursor: pointer; display: flex; align-items: center; justify-content: center; transition: all 0.3s ease; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 14 12" fill="none"><path d="M12.3135 6.00089L1.51403 6.00088M5.62842 10.6289L1.00008 6.00057L5.62842 1.37223" stroke="#0B192C" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>
  </button>
  <button data-carousel="next" class="projects__arrow-next history__arrow-w swiper-button-next" aria-label="Sonraki Proje" style="position: static; margin: 0; width: 4.5rem; height: 4.5rem; border-radius: 50%; background: #fff; border: 1px solid rgba(0,0,0,0.15); cursor: pointer; display: flex; align-items: center; justify-content: center; transition: all 0.3s ease; box-shadow: 0 4px 12px rgba(0,0,0,0.08);">
    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 14 12" fill="none"><path d="M1.6875 6.00009H12.4869M8.37256 1.37207L13.0009 6.00041L8.37256 10.6287" stroke="#0B192C" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>
  </button>
</div>"""

target_slider_end = """milimetrik birleim detaylarnn retimi.</p></div></div></div></div>"""
if target_slider_end in content and "projects__arrow-prev" not in content:
    content = content.replace(target_slider_end, target_slider_end[:-12] + arrows_html, 1)
else:
    # Fallback search if encoding differed slightly
    idx = content.find("projects__desc")
    if idx != -1 and "projects__arrow-prev" not in content:
        idx_end = content.find("</div></div></div></div>", idx)
        if idx_end != -1:
            content = content[:idx_end+24] + "\n" + arrows_html[12:] + content[idx_end+24:]

# 3. Enhance bottom script with periodic swiper unlocker and drag fallback
old_bottom = content[content.rfind("<script>"):content.rfind("</body>")]
new_bottom = """<script>
document.addEventListener('click', (e) => {
    const link = e.target.closest('a[href^="#"]');
    if (!link) return;
    const targetId = link.getAttribute('href');
    if (targetId === '#' || targetId === '') return;
    const targetEl = document.querySelector(targetId);
    if (targetEl) {
        e.preventDefault();
        e.stopImmediatePropagation();
        if (window.__lenisInstance) {
            window.__lenisInstance.scrollTo(targetEl, { duration: 1.2, offset: 0 });
        } else if (window.__locomotiveScrollInstance) {
            window.__locomotiveScrollInstance.scrollTo(targetEl, { duration: 1.2, offset: 0 });
        } else {
            targetEl.scrollIntoView({ behavior: 'smooth' });
        }
    }
}, true);

// Universal Swiper Unlocker & Drag Handler
setInterval(() => {
    document.querySelectorAll('.swiper, .projects__cl-w').forEach(el => {
        if (el.swiper && !el.swiper.__unlockedDrag) {
            el.swiper.params.allowTouchMove = true;
            el.swiper.params.simulateTouch = true;
            el.swiper.params.grabCursor = true;
            el.swiper.allowTouchMove = true;
            el.swiper.update();
            el.swiper.__unlockedDrag = true;
        }
    });
}, 500);

document.addEventListener('DOMContentLoaded', () => {
    setTimeout(() => {
        const sliderEl = document.querySelector('.projects__cl-w');
        const prevBtn = document.querySelector('.projects__arrow-prev');
        const nextBtn = document.querySelector('.projects__arrow-next');

        if (prevBtn && nextBtn) {
            prevBtn.addEventListener('click', (e) => {
                e.preventDefault();
                if (sliderEl && sliderEl.swiper) sliderEl.swiper.slidePrev();
                else if (sliderEl) sliderEl.scrollBy({ left: -320, behavior: 'smooth' });
            });
            nextBtn.addEventListener('click', (e) => {
                e.preventDefault();
                if (sliderEl && sliderEl.swiper) sliderEl.swiper.slideNext();
                else if (sliderEl) sliderEl.scrollBy({ left: 320, behavior: 'smooth' });
            });
        }

        // Mouse click and drag fallback
        if (sliderEl && !sliderEl.__dragAttached) {
            sliderEl.__dragAttached = true;
            let isDown = false, startX, scrollLeft;
            sliderEl.addEventListener('mousedown', (e) => {
                isDown = true;
                sliderEl.classList.add('active-drag');
                startX = e.pageX - sliderEl.offsetLeft;
                scrollLeft = sliderEl.scrollLeft;
            });
            sliderEl.addEventListener('mouseleave', () => { isDown = false; sliderEl.classList.remove('active-drag'); });
            sliderEl.addEventListener('mouseup', () => { isDown = false; sliderEl.classList.remove('active-drag'); });
            sliderEl.addEventListener('mousemove', (e) => {
                if (!isDown) return;
                const x = e.pageX - sliderEl.offsetLeft;
                const walk = (x - startX) * 2;
                if (!sliderEl.swiper) {
                    sliderEl.scrollLeft = scrollLeft - walk;
                }
            });
        }
    }, 800);
});
</script>\n"""

if old_bottom != -1:
    content = content[:content.rfind("<script>")] + new_bottom + "</body></html>"

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully updated index.html with horizontal scroll unlockers and navigation arrows!")
