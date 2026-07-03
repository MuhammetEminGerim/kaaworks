import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Clean up header nav block so padding matches original Webflow coordinates exactly (fixes indicator misalignment!)
old_css_pattern = r'/\* Header Nav: Bordo bg, white text \*/.*?(?=\.header__logo \{)'

new_css = """/* Header Nav: Bordo bg, white text */
.header__nav {
    background-color: #6B1D2F !important;
    border-radius: 8rem !important;
    height: 3.8rem !important;
    padding-left: 0.6rem !important;
    padding-right: 0.6rem !important;
    box-shadow: 0 1rem 2rem rgba(0, 0, 0, 0.15) !important;
    -webkit-backdrop-filter: blur(5px) !important;
    backdrop-filter: blur(5px) !important;
}
.header_link,
.header__item,
.header__item div {
    color: #FAF5F5 !important;
}
.header_link:hover,
.header_link:hover div {
    opacity: 0.85 !important;
}

/* Header indicator: tam ortalı, şık cam efekti */
#indicator.header__indicator,
.header__indicator {
    background-color: rgba(255, 255, 255, 0.18) !important;
    border: none !important;
    border-color: transparent !important;
    box-shadow: none !important;
    outline: none !important;
    border-radius: 4rem !important;
}

"""

content = re.sub(old_css_pattern, new_css, content, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Cleaned header nav & indicator CSS successfully.")
