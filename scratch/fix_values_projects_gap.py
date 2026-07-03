with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add CSS rules to our custom style block
css_override = """
/* Tighten Gap Between Vizyon (#valuesSticky) and Projeler (#projects) */
.s.is--values, #valuesSticky, .values-w {
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
}
.s.is--projects {
    padding-top: 3rem !important;
    margin-top: 0 !important;
}
"""

# Insert CSS before closing style tag of our override
idx_style = content.find("/* KAA Works Customized Studio Theme Overrides */")
if idx_style != -1:
    idx_style_end = content.find("</style>", idx_style)
    if idx_style_end != -1:
        content = content[:idx_style_end] + css_override + "\n" + content[idx_style_end:]

# 2. Add ScrollTrigger gap tightener script before </body>
script_gap_fix = """
// Eliminate giant GSAP ScrollTrigger pin spacer void between Vizyon and Projeler
(function() {
    function fixValuesProjectsScrollGap() {
        var ST = window.ScrollTrigger || (window.gsap && (window.gsap.plugins ? window.gsap.plugins.ScrollTrigger : (window.gsap.core && window.gsap.core.globals ? window.gsap.core.globals().ScrollTrigger : null)));
        if (!ST || !ST.getAll) return;
        var modified = false;
        ST.getAll().forEach(function(st) {
            if (st.trigger && (st.trigger.id === 'valuesSticky' || st.trigger.id === 'values' || st.trigger.classList.contains('is--values'))) {
                if (st.vars && st.vars.end && (typeof st.vars.end === 'string') && (st.vars.end.indexOf('250%') !== -1 || st.vars.end.indexOf('350%') !== -1)) {
                    st.vars.end = "115% 100%";
                    modified = true;
                }
            }
            if (st.trigger && st.trigger.id === 'projects') {
                if (st.vars && st.vars.end && (typeof st.vars.end === 'string') && (st.vars.end.indexOf('250%') !== -1 || st.vars.end.indexOf('350%') !== -1)) {
                    st.vars.start = "0% 95%";
                    st.vars.end = "+=110% 85%";
                    modified = true;
                }
            }
        });
        if (modified) {
            ST.refresh();
        }
    }
    window.addEventListener('load', function() {
        setTimeout(fixValuesProjectsScrollGap, 200);
        setTimeout(fixValuesProjectsScrollGap, 700);
        setTimeout(fixValuesProjectsScrollGap, 1500);
    });
})();
"""

idx_body = content.rfind("</body>")
if idx_body != -1:
    content = content[:idx_body] + "<script>" + script_gap_fix + "</script>\n" + content[idx_body:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully applied CSS & ScrollTrigger adjustments to eliminate the gap between Vizyon and Projeler!")
