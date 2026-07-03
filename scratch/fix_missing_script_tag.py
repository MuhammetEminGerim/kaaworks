with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

bad_snippet = """// Force LocomotiveScroll / Lenis / ScrollTrigger to update heights after our slim footer applies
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
</script>"""

good_snippet = """<script>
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
</script>"""

if bad_snippet in content:
    content = content.replace(bad_snippet, good_snippet)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed missing <script> tag for scroll refresh script.")
