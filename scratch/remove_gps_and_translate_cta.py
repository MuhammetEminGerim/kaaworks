with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace Get in touch with Turkish
content = content.replace(">Get in touch<", ">İletişime Geçin<")

# Remove gps-w block
idx_gps = content.find('<div class="gps-w">')
if idx_gps != -1:
    idx_end = content.find('</div></a>', idx_gps)
    if idx_end != -1:
        content = content[:idx_gps] + content[idx_end+len('</div>'):]

# Also ensure CSS hides .gps-w if any remnant exists
gps_hide_css = """/* Hide unwanted GPS coordinates under contact CTA */
.gps-w, .cta__gps {
    display: none !important;
}
"""

if "Hide unwanted GPS coordinates" not in content:
    idx = content.find("/* Header CTA Button Styling")
    if idx != -1:
        content = content[:idx] + gps_hide_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Removed GPS coordinates and translated Get in touch to Turkish.")
