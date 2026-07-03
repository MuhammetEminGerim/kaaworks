with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

idx_logo = content.find('class="header__logo w-inline-block w--current"')
if idx_logo != -1:
    idx_end = content.find('</a>', idx_logo) + len('</a>')
    new_logo_tag = 'class="header__logo w-inline-block w--current" style="display: flex; align-items: center; text-decoration: none;"><img src="assets/kaa-logo.png" alt="KAA Works Logo" class="navbar__brand-img" style="height: 4.2rem; width: auto; object-fit: contain; display: block;" /></a>'
    content = content[:idx_logo] + new_logo_tag + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully replaced logo with assets/kaa-logo.png tag.")
