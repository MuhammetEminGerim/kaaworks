with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace raise__stats-w block with exact clean architectural stats without app.js countdown/scrambler conflicts
idx_stats_start = content.find('<div class="w-layout-grid raise__stats-w">')
if idx_stats_start != -1:
    idx_stats_end = content.find('</div></div></div>', idx_stats_start)
    if idx_stats_end != -1:
        clean_stats_html = """<div class="w-layout-grid raise__stats-w">
    <div class="raise__stats">
        <div class="raise__number" style="font-size: 2.2rem !important; font-weight: 600 !important; color: #FFFFFF !important;">15+</div>
        <div class="raise__desc u-text-fade">Yıllık Mimari Deneyim</div>
    </div>
    <div class="raise__stats">
        <div class="raise__number" style="font-size: 2.2rem !important; font-weight: 600 !important; color: #FFFFFF !important;">120+</div>
        <div class="raise__desc u-text-fade">Tamamlanan Proje</div>
    </div>
    <div class="raise__stats">
        <div class="raise__number" style="font-size: 2.2rem !important; font-weight: 600 !important; color: #FFFFFF !important;">14</div>
        <div class="raise__desc u-text-fade">Uluslararası Tasarım Ödülü</div>
    </div>
</div>"""
        content = content[:idx_stats_start] + clean_stats_html + content[idx_stats_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated footer stats clean and removed JS conflicts.")
