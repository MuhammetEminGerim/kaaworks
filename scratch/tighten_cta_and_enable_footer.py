with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Un-comment the footer so the page doesn't abruptly end in empty space after CTA
idx_start = content.find("<!-- TEMPORARILY DISABLED FOOTER FOR TESTING")
if idx_start != -1:
    idx_end = content.find("-->", idx_start)
    if idx_end != -1:
        footer_block = content[idx_start:idx_end+3]
        clean_footer = footer_block.replace("<!-- TEMPORARILY DISABLED FOOTER FOR TESTING\n", "").replace("\n-->", "")
        content = content[:idx_start] + clean_footer + content[idx_end+3:]

# 2. Tighten .s.is--cta spacing so there is never excess gap
cta_tight_css = """/* Tighten Contact CTA Section Spacing */
html body .s.is--cta,
section.s.is--cta {
    height: auto !important;
    min-height: 15rem !important;
    max-height: 25rem !important;
    padding-top: 5rem !important;
    padding-bottom: 5rem !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    overflow: hidden !important;
}
.s.is--cta .c.is--full {
    padding: 0 !important;
    margin: 0 !important;
}
.clouds__gl {
    display: none !important;
}
"""

if "Tighten Contact CTA Section Spacing" not in content:
    idx = content.find("/* Hide unwanted GPS coordinates")
    if idx != -1:
        content = content[:idx] + cta_tight_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Restored footer and tightened CTA section spacing.")
