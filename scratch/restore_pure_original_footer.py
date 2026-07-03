import re

original_path = r"c:\Users\emin\Desktop\www.clearwater.london\index.html"
target_path = r"c:\Users\emin\Desktop\serat\index.html"

with open(original_path, "r", encoding="utf-8") as f:
    orig_content = f.read()

# Extract the exact footer from original
footer_match = re.search(r'<footer.*?</footer>', orig_content, re.DOTALL)
if not footer_match:
    raise ValueError("Original footer not found!")

original_footer = footer_match.group(0)

# Adapt ONLY text/links inside the original footer as we did in the very beginning
replacements = [
    ("Our Socials", "Sosyal Medya"),
    ("https://www.instagram.com/offbrand.studio", "https://www.instagram.com/kaaworks"),
    ("https://www.linkedin.com/company/itsoffbrand", "https://www.linkedin.com/company/kaaworks"),
    ("https://x.com/itsoffbrand", "https://x.com/kaaworks"),
    ("A transformative hub providing accessible services for all, fostering community resilience and growth.", 
     "Mekanın ruhunu, malzemenin dürüstlüğünü ve formun sınırlarını araştırıyoruz. Karaköy stüdyomuzda, çevreyle diyalog kuran sürdürülebilir, çağdaş ve estetik mimari tasarımlar üretiyoruz."),
    ("Get in touch.", "Bize Ulaşın."),
    ("Full name", "Adınız Soyadınız"),
    ("Phone number", "Telefon"),
    ("Phone *", "Telefon *"),
    ("Request contact", "Gönder"),
    ("Thank you! Your submission has been received!", "Teşekkürler! Mesajınız başarıyla iletildi."),
    ("Oops! Something went wrong while submitting the form.", "Hata! Gönderim sırasında bir sorun oluştu."),
    ("KAA Works 2025 ©", "KAA Works 2026 ©"),
    ("Site by OFF+BRAND.", "KAA Works Tasarım Atölyesi."),
    ("https://www.itsoffbrand.com/", "https://kaaworks.com/"),
]

adapted_footer = original_footer
for src, tgt in replacements:
    adapted_footer = adapted_footer.replace(src, tgt)

with open(target_path, "r", encoding="utf-8") as f:
    target_content = f.read()

# Remove any CSS overrides related to footer height/padding/hiding inside <style> blocks
target_content = re.sub(r'/\*\s*Compact Footer Layout Restoration overrides\s*\*/.*?(?=\</style\>|\@media|\/\*)', '', target_content, flags=re.DOTALL)
target_content = re.sub(r'\.s\.is--footer\s*\{[^}]*\}', '', target_content)
target_content = re.sub(r'\.footer-w\s*\{[^}]*\}', '', target_content)
target_content = re.sub(r'\.w-layout-grid\.footer\s*\{[^}]*\}', '', target_content)
target_content = re.sub(r'\.footer__form-w\s*\{[^}]*\}', '', target_content)
target_content = re.sub(r'\.raise__progress-w,\s*\.raise__stats-w\s*\{[^}]*\}', '', target_content)
target_content = re.sub(r'\.footer__legal-w\s*\{[^}]*\}', '', target_content)

# Also remove any media query rules affecting footer grid
target_content = re.sub(r'\.w-layout-grid\.footer\s*\{\s*grid-template-columns:[^}]*\}', '', target_content)

# Replace the current footer in target_content with the exact adapted original footer
target_content = re.sub(r'<footer.*?</footer>', adapted_footer, target_content, flags=re.DOTALL)

with open(target_path, "w", encoding="utf-8") as f:
    f.write(target_content)

print("Footer restored EXACTLY to original Webflow state without any height/layout modifications!")
