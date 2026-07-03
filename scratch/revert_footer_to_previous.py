with open("C:/Users/emin/Desktop/www.clearwater.london/index.html", "r", encoding="utf-8") as f_orig:
    orig_content = f_orig.read()

with open("index.html", "r", encoding="utf-8") as f_curr:
    curr_content = f_curr.read()

# Extract exact original Clearwater footer HTML
idx_orig_footer = orig_content.find('<footer')
idx_orig_footer_end = orig_content.find('</footer>', idx_orig_footer) + len('</footer>')
exact_orig_footer_html = orig_content[idx_orig_footer:idx_orig_footer_end]

# Apply only our clean Turkish translations as they were before any footer redesign/tidy attempt
previous_footer_html = exact_orig_footer_html
previous_footer_html = previous_footer_html.replace('Our Socials', 'Sosyal Medya')
previous_footer_html = previous_footer_html.replace('https://www.instagram.com/offbrand.studio', 'https://www.instagram.com/kaaworks')
previous_footer_html = previous_footer_html.replace('https://www.linkedin.com/company/itsoffbrand', 'https://www.linkedin.com/company/kaaworks')
previous_footer_html = previous_footer_html.replace('https://x.com/itsoffbrand', 'https://x.com/kaaworks')

old_desc = 'A transformative hub providing accessible services for all, fostering community resilience and growth.'
new_desc = 'Mekanın ruhunu, malzemenin dürüstlüğünü ve formun sınırlarını araştırıyoruz. Karaköy stüdyomuzda, çevreyle diyalog kuran sürdürülebilir, çağdaş ve estetik mimari tasarımlar üretiyoruz.'
previous_footer_html = previous_footer_html.replace(old_desc, new_desc)

previous_footer_html = previous_footer_html.replace('Request Contact', 'Bize Ulaşın.')
previous_footer_html = previous_footer_html.replace('First Name', 'Adınız Soyadınız')
previous_footer_html = previous_footer_html.replace('Email *', 'Email *')
previous_footer_html = previous_footer_html.replace('Phone *', 'Telefon *')
previous_footer_html = previous_footer_html.replace('<div class="button__text-inner">Submit</div>', '<div class="button__text-inner">Gönder</div>')
previous_footer_html = previous_footer_html.replace('Thank you! Your submission has been received!', 'Teşekkürler! Mesajınız başarıyla iletildi.')
previous_footer_html = previous_footer_html.replace('Oops! Something went wrong while submitting the form.', 'Hata! Gönderim sırasında bir sorun oluştu.')

previous_footer_html = previous_footer_html.replace('Clearwater 2025 ', 'KAA Works 2026 ')
previous_footer_html = previous_footer_html.replace('Design by Offbrand.', 'KAA Works Tasarım Atölyesi.')
previous_footer_html = previous_footer_html.replace('https://www.offbrand.studio/', 'https://kaaworks.com/')

# Replace current footer tag with exact previous footer HTML
idx_curr_footer = curr_content.find('<footer')
idx_curr_footer_end = curr_content.find('</footer>', idx_curr_footer) + len('</footer>')
if idx_curr_footer != -1 and idx_curr_footer_end != -1:
    curr_content = curr_content[:idx_curr_footer] + previous_footer_html + curr_content[idx_curr_footer_end:]

# Restore the exact previous CSS override for footer
idx_bad_css = curr_content.find('/* Clean Professional Footer Spacing */')
if idx_bad_css == -1:
    idx_bad_css = curr_content.find('/* Eliminate any phantom height or stretching on Footer')
if idx_bad_css == -1:
    idx_bad_css = curr_content.find('/* Ultra-Sleek & Tidy')

if idx_bad_css != -1:
    idx_end_css = curr_content.find('/* Ensure Sergiler section fills viewport cleanly', idx_bad_css)
    if idx_end_css == -1:
        idx_end_css = curr_content.find('/* Architectural What We Do', idx_bad_css)
    
    if idx_end_css != -1:
        exact_prev_css = """/* Eliminate any phantom height or stretching on Footer */
html body .s.is--footer,
footer.s.is--footer,
section.s.is--footer {
    padding-top: 1.5rem !important;
    padding-bottom: 0.8rem !important;
    min-height: 0 !important;
    height: max-content !important;
    max-height: none !important;
    background-color: #1b1b1b !important;
}
html body .s.is--footer .c,
footer.s.is--footer .c {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    min-height: 0 !important;
    height: max-content !important;
}
html body .s.is--footer .footer-w,
footer.s.is--footer .footer-w {
    grid-row-gap: 1.2rem !important;
    row-gap: 1.2rem !important;
    gap: 1.2rem !important;
    margin: 0 !important;
    padding: 0 !important;
    min-height: 0 !important;
    height: max-content !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: flex-start !important;
}
html body .s.is--footer .footer,
footer.s.is--footer .footer {
    display: grid !important;
    grid-template-columns: 14rem 1fr 42rem !important;
    grid-column-gap: 3.5rem !important;
    grid-row-gap: 0 !important;
    width: 100% !important;
    max-width: 128rem !important;
    margin: 0 auto !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
}
"""
        curr_content = curr_content[:idx_bad_css] + exact_prev_css + "\n" + curr_content[idx_end_css:]

with open("index.html", "w", encoding="utf-8") as f_out:
    f_out.write(curr_content)

print("Reverted footer 100% back to exact previous state.")
