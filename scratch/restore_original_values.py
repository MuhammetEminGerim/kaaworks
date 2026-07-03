with open("C:/Users/emin/Desktop/www.clearwater.london/index.html", "r", encoding="utf-8") as f_orig:
    orig_content = f_orig.read()

idx_orig_start = orig_content.find('<section id="values"')
idx_orig_end = orig_content.find('</section>', idx_orig_start) + len('</section>')
orig_values_section = orig_content[idx_orig_start:idx_orig_end]

# Translate copy inside orig_values_section
orig_values_section = orig_values_section.replace("Our Values", "Vizyonumuz")
orig_values_section = orig_values_section.replace("Human-centric, inclusive and forward-thinking.", "Rafine, çağdaş ve sürdürülebilir mimari.")
old_eng_para = """<span class="value__desc01">We build spaces that serve people first, ensuring <br/>inclusivity and accessibility.</span> <span class="value__desc02">We connect across <br/>communities and collaborate with local <br/>stakeholders.</span> <span class="value__desc03">We turn vision into vitality, creating <br/>transformative hubs that foster resilience, health, <br/>and thriving communities.</span>"""
new_tr_para = """<span class="value__desc01">Form ve fonksiyon dengesini gözeterek insana ve çevreye değer katan mekanlar kuruyoruz.</span> <span class="value__desc02">Topoğrafyanın verilerini dinliyor, yerel malzeme ve dokuları modern yöntemlerle işliyoruz.</span> <span class="value__desc03">Mimarinin geleceğini estetik ve sürdürülebilirlikle şekillendiriyor; <br/>sağlıklı, dayanıklı ve zengin toplumsal bağlar kuran <br/>yaşam merkezleri tasarlıyoruz.</span>"""
orig_values_section = orig_values_section.replace(old_eng_para, new_tr_para)

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove hacky CSS from fix_vizyon_animation.py
if "/* Force Vizyon photo collage to always display fully opened" in content:
    idx_css = content.find("/* Force Vizyon photo collage to always display fully opened")
    idx_css_end = content.find("/* Ensure project descriptions and cards never get clipped", idx_css)
    if idx_css != -1 and idx_css_end != -1:
        content = content[:idx_css] + content[idx_css_end:]

# Also remove any override on .s.is--values padding if it interferes
content = content.replace(".s.is--projects,\n.s.is--values,\n.s.is--history,\n.s.is--community {\n    padding-top: 8.5rem !important;\n}", ".s.is--projects,\n.s.is--history,\n.s.is--community {\n    padding-top: 8.5rem !important;\n}")

# Replace current values section with exact clean clearwater values section
idx_start = content.find('<section id="values"')
idx_end = content.find('</section>', idx_start) + len('</section>')
if idx_start != -1 and idx_end != -1:
    content = content[:idx_start] + orig_values_section + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Restored exact original clearwater animation logic for values section.")
