with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

trap_script = """<script>
(function() {
    Object.defineProperty(Object.prototype, 'locomotiveScroll', {
        set: function(val) {
            this.__locomotiveScroll = val;
            window.__locomotiveScrollInstance = val;
            if (val && val.lenisInstance) {
                window.__lenisInstance = val.lenisInstance;
            }
        },
        get: function() {
            return this.__locomotiveScroll;
        },
        configurable: true
    });
})();
</script>"""

if "__locomotiveScrollInstance" not in content:
    content = content.replace("<head>", "<head>" + trap_script, 1)

old_bottom_idx = content.rfind("<script>\ndocument.addEventListener('DOMContentLoaded', () => {")
if old_bottom_idx != -1:
    content = content[:old_bottom_idx] + """<script>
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
</script>
</body></html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated index.html with Lenis scroll trap and universal capture click listener!")
