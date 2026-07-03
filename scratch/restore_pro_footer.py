with open("C:/Users/emin/Desktop/www.clearwater.london/index.html", "r", encoding="utf-8") as f_orig:
    orig_content = f_orig.read()

with open("index.html", "r", encoding="utf-8") as f_curr:
    curr_content = f_curr.read()

# 1. Extract the exact pristine footer HTML from original Clearwater
idx_orig_footer = orig_content.find('<footer')
idx_orig_footer_end = orig_content.find('</footer>', idx_orig_footer) + len('</footer>')
orig_footer_html = orig_content[idx_orig_footer:idx_orig_footer_end]

# Customize original footer HTML for KAA Works with architectural elegance
custom_footer_html = orig_footer_html
custom_footer_html = custom_footer_html.replace('Our Socials', 'Sosyal Medya')
custom_footer_html = custom_footer_html.replace('https://www.instagram.com/offbrand.studio', 'https://www.instagram.com/kaaworks')
custom_footer_html = custom_footer_html.replace('https://www.linkedin.com/company/itsoffbrand', 'https://www.linkedin.com/company/kaaworks')
custom_footer_html = custom_footer_html.replace('https://x.com/itsoffbrand', 'https://x.com/kaaworks')

# Replace vision paragraph
old_desc = 'A transformative hub providing accessible services for all, fostering community resilience and growth.'
new_desc = 'Mekanın ruhunu, malzemenin dürüstlüğünü ve formun sınırlarını araştırıyoruz. Karaköy stüdyomuzda çevreyle diyalog kuran zamansız, sürdürülebilir ve estetik mimari yapılar tasarlıyoruz.'
custom_footer_html = custom_footer_html.replace(old_desc, new_desc)

# Replace crowdfunding stats with prestigious architectural metrics
custom_footer_html = custom_footer_html.replace('7.000.000,00', '15+')
custom_footer_html = custom_footer_html.replace('Raised of 25,00M', 'Yıllık Mimari Deneyim')

custom_footer_html = custom_footer_html.replace('417', '120+')
custom_footer_html = custom_footer_html.replace('Private backers', 'Tamamlanan Proje')

custom_footer_html = custom_footer_html.replace('120', '14')
custom_footer_html = custom_footer_html.replace('Days left', 'Uluslararası Ödül')

# Replace form headings and placeholders
custom_footer_html = custom_footer_html.replace('Request Contact', 'Bize Ulaşın.')
custom_footer_html = custom_footer_html.replace('First Name', 'Adınız Soyadınız')
custom_footer_html = custom_footer_html.replace('Email *', 'E-posta *')
custom_footer_html = custom_footer_html.replace('Phone *', 'Telefon *')
custom_footer_html = custom_footer_html.replace('<div class="button__text-inner">Submit</div>', '<div class="button__text-inner">Gönder</div>')
custom_footer_html = custom_footer_html.replace('Thank you! Your submission has been received!', 'Teşekkürler! Mesajınız başarıyla iletildi.')
custom_footer_html = custom_footer_html.replace('Oops! Something went wrong while submitting the form.', 'Hata! Gönderim sırasında bir sorun oluştu.')

# Replace legal text
custom_footer_html = custom_footer_html.replace('Clearwater 2025 ', 'KAA Works 2026 ')
custom_footer_html = custom_footer_html.replace('Design by Offbrand.', 'KAA Works Mimarlık Stüdyosu.')
custom_footer_html = custom_footer_html.replace('https://www.offbrand.studio/', 'https://kaaworks.com/')

# Now replace current footer tag with custom_footer_html
idx_curr_footer = curr_content.find('<footer')
idx_curr_footer_end = curr_content.find('</footer>', idx_curr_footer) + len('</footer>')
if idx_curr_footer != -1 and idx_curr_footer_end != -1:
    curr_content = curr_content[:idx_curr_footer] + custom_footer_html + curr_content[idx_curr_footer_end:]

# 2. Remove all amateurish custom CSS overrides we injected for footer
idx_bad_css = curr_content.find('/* Ultra-Sleek & Tidy Architectural Footer Layout */')
if idx_bad_css == -1:
    idx_bad_css = curr_content.find('/* Eliminate any phantom height or stretching on Footer')

if idx_bad_css != -1:
    idx_end_css = curr_content.find('/* Ensure Sergiler section fills viewport cleanly', idx_bad_css)
    if idx_end_css == -1:
        idx_end_css = curr_content.find('/* Architectural What We Do', idx_bad_css)
    
    if idx_end_css != -1:
        # Just restore simple clean spacing override for footer
        clean_footer_css = """/* Clean Professional Footer Spacing */
html body .s.is--footer,
footer.s.is--footer {
    padding-top: 3rem !important;
    padding-bottom: 2rem !important;
    min-height: auto !important;
    height: max-content !important;
    background-color: #151515 !important;
}
"""
        curr_content = curr_content[:idx_bad_css] + clean_footer_css + "\n" + curr_content[idx_end_css:]

# 3. Refine Team / What We Do section: remove red asterisks and elevate visual professionalism
curr_content = curr_content.replace('<div class="team__icon-burst">✻</div>', '')

with open("index.html", "w", encoding="utf-8") as f_out:
    f_out.write(curr_content)

print("Restored ultra-professional original Clearwater footer layout with architectural metrics.")
