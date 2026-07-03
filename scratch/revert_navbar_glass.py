with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

solid_css = """/* Header Navbar Capsule - Exact Match with CTA Button (Burgundy & White Neuemontreal) */
@media screen and (min-width: 992px) {
    .header__nav {
        background-color: #6B1D2F !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        box-shadow: 0 0.8rem 2.4rem rgba(107, 29, 47, 0.35) !important;
    }
}"""

idx = content.find("/* Header Navbar Capsule")
idx_end = content.find(".header__nav .header_link,", idx)
if idx != -1 and idx_end != -1:
    content = content[:idx] + solid_css + "\n" + content[idx_end:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Reverted cleanly.")
