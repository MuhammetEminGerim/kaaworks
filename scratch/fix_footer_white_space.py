with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Ensure html and body backgrounds match the dark footer so overscroll/extra scroll never reveals a white bar
overscroll_css = """/* Prevent white overscroll/bottom bar under footer */
html {
    background-color: #1b1b1b !important;
}
body {
    background-color: var(--color-background-base, #1b1b1b) !important;
    min-height: 100vh !important;
}
"""

if "Prevent white overscroll" not in content:
    content = content.replace("/* Background morphing theme configs */", overscroll_css + "\n/* Background morphing theme configs */")

# 2. Add locomotiveScroll update trigger on load so smooth scroll limit recalibrates after DOM/image loading
loco_update_js = """
// Recalibrate Locomotive Scroll height limit after page & images load to prevent bottom blank void
window.addEventListener('load', () => {
    const updateLoco = () => {
        if (window.locomotiveScroll) window.locomotiveScroll.update();
        if (window.scrollInstance && window.scrollInstance.locomotiveScroll) window.scrollInstance.locomotiveScroll.update();
    };
    setTimeout(updateLoco, 300);
    setTimeout(updateLoco, 1000);
    setTimeout(updateLoco, 2500);
});
"""

if "Recalibrate Locomotive Scroll" not in content:
    content = content.replace("</script>\n</body>", loco_update_js + "\n</script>\n</body>")
    content = content.replace("</script>\n\n</body>", loco_update_js + "\n</script>\n</body>")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed footer bottom white bar and added scroll update triggers.")
