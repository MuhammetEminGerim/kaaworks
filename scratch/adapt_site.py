import os
import re

html_path = r"c:\Users\emin\Desktop\serat\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Define replacements list (source, target)
replacements = [
    # Metadata & Titles
    ("<title>Home</title>", "<title>KAA Works | Mimarlık & Tasarım Stüdyosu</title>"),
    ("Clearwater Wellness", "KAA Works"),
    ("Clearwater", "KAA Works"),
    ("clearwater.london", "kaaworks.com"),
    
    # Hero Title & Subtitle replacements
    ("Building", "Sessiz"),
    ("Mindful city living", "Kütleler"),
    ("wellness", "boşluk"),
    ("Wellness", "Boşluk"),
    ("Near the water", "Akışkan Mekanlar"),
    ("into", "ve"),
    ("Calm spaces", "Formlar"),
    ("the City", "Karaköy"),
    ("Long-term wellbeing", "Tasarım Stüdyosu"),
    
    # Hero description
    ("Rethinking urban land use to prioritise wellbeing, accessibility and community care. A visionary new concept in Canada Water, soon to be home to a diverse array of wellness spaces designed to support mental wellbeing.", 
     "Mekanın ruhunu, malzemenin dürüstlüğünü ve formun sınırlarını araştırıyoruz. Karaköy stüdyomuzda, çevreyle diyalog kuran sürdürülebilir, çağdaş ve estetik mimari tasarımlar üretiyoruz."),
    
    # Menu Links / Navigation
    ("Values", "Vizyon"),
    ("Projects", "Projeler"),
    ("History", "Süreç"),
    ("Community", "Sergiler"),
    ("Contact Us", "Bize Ulaşın"),
    
    # Interactive hotspots on structural model
    ("Yoga &amp; Mindfulness", "AURA Pavilion"),
    ("Yoga & Mindfulness", "AURA Pavilion"),
    ("Mindful Stay Hotel", "NEXUS Plaza"),
    ("Holistic Health Centre", "VISTA Cliff House"),
    
    # Values section
    ("Human-centric, inclusive and forward-thinking.", "Rafine, çağdaş ve sürdürülebilir mimari."),
    ("Our Values", "Tasarım Felsefemiz"),
    ("We build spaces that serve people first, ensuring <br/>inclusivity and accessibility.", "Form ve fonksiyon dengesini gözeterek insana ve çevreye değer katan mekanlar kuruyoruz."),
    ("We connect across <br/>communities and collaborate with local <br/>stakeholders.", "Topoğrafyanın verilerini dinliyor, yerel malzeme ve dokuları modern yöntemlerle işliyoruz."),
    ("We turn vision into vitality, creating <br/>transformative hubs that foster resilience, health, <br/>and thriving communities.", "Eskiz kağıdından şantiyeye kadar her aşamada dürüst detayların ve tektonik kalitenin izini sürüyoruz."),
    
    # Projects Section
    ("Featured &nbsp;projects", "ÖNE ÇIKAN PROJELER"),
    ("Discover our projects", "Seçilmiş Çalışmalar"),
    ("Wellness &amp; Spa Sanctuary", "AURA Pavilion - İstanbul"),
    ("A calming space offering treatments and therapies to support wellbeing and balance.", "Ahşap lamine kabuk strüktürüyle inşa edilmiş ödüllü kamusal enstalasyon."),
    ("Mindful Stay Hotel", "NEXUS Plaza - Ankara"),
    ("A hotel experience rooted in rest and renewal, catering to guests seeking a wellness-focused escape.", "Brütalist beton bloklar ile yapısal çeliğin gökyüzüne uzandığı iş ve yaşam merkezi."),
    ("Yoga &amp; Mindfulness", "VISTA Cliff House - İzmir"),
    ("Dedicated studios and tranquil spaces for yoga, breathwork and reflective meditation practice for all levels.", "Ege kıyısında uçurum kenarına gömülü, structural çelik ve cam konsollu villa."),
    ("Fitness &amp; Recreation Space", "KINETIC Shells - Muğla"),
    ("Inclusive gym and active zone with classes and open areas for body movement and community sport.", "Doğal tepe formlarını taklit eden ince beton kabuklar ve kinetik cephe sistemleri."),
    ("Holistic Health Centre", "KAA Works Studio - İstanbul"),
    ("A space for natural and alternative therapies, delivered by qualified professionals.", "Fikirlerimizin doğduğu, Karaköy'deki ana tasarım ve üretim atölyemiz."),
    ("Counselling &amp; Support Hub", "Dijital Fabrikasyon"),
    ("For mental wellbeing support, with services ranging from drop-in sessions to long-term care, open to all.", "CNC ve robotik imalat teknolojileriyle milimetrik birleşim detaylarının üretimi."),
    
    # History section
    ("Our History", "METODOLOJİ"),
    ("Our project timeline", "Tasarım Kronolojimiz"),
    ("Discovery: following conversations with local officials, it became clear that Canada Water lacked the infrastructure to support mental wellbeing on a community scale.",
     "Konsept & Eskiz: Arazi konumunun, manzarayla olan ilişiğinin ve rüzgar/güneş açılarının analiz edilerek ilk eskizlerin çizilmesi."),
    ("Concept Development: initial visioning and feasibility work began - mapping opportunities for land use, wellness services and stakeholder engagement.",
     "Parametrik Modelleme: Taslakların bilgisayar ortamında Grasshopper ve özel algoritmalarla 3D formlara dönüştürülmesi."),
    ("First Fundraising Round Begins: funding conversations initiated with investors and social impact funds, committed to wellness and community regeneration.",
     "Detay ve Projelendirme: Malzeme prototiplerinin yapılması, CNC mockup çalışmaları ve milimetrik detay çözümleri."),
    ("Design &amp; Planning Phase: architectural planning and service design to create a deliverable roadmap for the next phase of development and growth.&nbsp;",
     "Yapım ve Uygulama: Prefabrik elemanların şantiyede robotik montajı ve yapının teslim edilmesi."),
    
    # Community events section
    ("Our Community\u2028and Events", "Topluluk & Etkinlikler"),
    ("Our Community and Events", "Topluluk & Etkinlikler"),
    ("Our Community", "KAA Works"),
    ("Stay up to date with the latest announcements, milestones, and stories shaping Clearwater Wellness.", "KAA Works mimarlık atölyesinin son sergileri, yayınları ve tasarım üzerine makaleleri."),
    ("Events", "Etkinlikler"),
    ("Future of wellbeing: \u2028Focus group", "Geleceğin Mimarisi Söyleşisi"),
    ("Future of wellbeing: Focus group", "Geleceğin Mimarisi Söyleşisi"),
    ("Join local residents, wellbeing professionals and planners in an open discussion to help guide the vision for what the space should offer and why it matters.",
     "Sürdürülebilir şehircilik ve dijital fabrikasyon üzerine mimarlar ve öğrencilerle stüdyomuzda açık oturum."),
    ("Wellness in progress", "Yapı Fuarı Konsept Sergisi"),
    ("Concept showcase &amp; Q&amp;A Explore early plans and visuals for the development. Meet the team behind the project and ask your questions.&nbsp;",
     "Yeni konsept tasarımlarımızın maketlerinin ve fiziksel modellerinin sergilendiği tasarım buluşması."),
    ("Imagining a more mindful City: Site visit&nbsp;", "Şantiye ve Uygulama Gezisi"),
    ("Guided walk through the proposed site and surrounding area, sharing your ideas and insights on what a truly supportive wellness space should include.&nbsp;",
     "Yapımı devam eden projelerimizin detaylarını sahada canlı olarak incelediğimiz teknik atölye turu."),
    
    # Footer & general
    ("Site by OFF+BRAND.", "KAA Works Tasarım Ekibi."),
    ("Site by OFF+BRAND", "KAA Works"),
]

# Apply replacements
for src, tgt in replacements:
    content = content.replace(src, tgt)

# Replace the logo SVG with clean text logo KAA WORKS
logo_pattern = r'<a href="index\.html" role="button" aria-label="home" aria-current="page" class="header__logo w-inline-block w--current">.*?</a>'
logo_replacement = '<a href="index.html" role="button" aria-label="home" aria-current="page" class="header__logo w-inline-block w--current" style="text-decoration:none; font-family:\'Syne\', sans-serif; font-weight:800; font-size:24px; color:#252525; letter-spacing:1px;">◸ KAA WORKS</a>'
content = re.sub(logo_pattern, logo_replacement, content, flags=re.DOTALL)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Replacement complete successfully!")
