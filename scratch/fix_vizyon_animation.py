with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

vizyon_anim_fix = """/* Force Vizyon photo collage to always display fully opened in its gorgeous pristine state */
.value__shape-w {
    --progress: 1 !important;
    height: 46rem !important;
    max-height: 65vh !important;
    overflow: visible !important;
}
.value__shape01 {
    height: 45.5rem !important;
    transform: none !important;
}
.value__shape02 {
    height: 22.1rem !important;
    transform: none !important;
}
.value__shape03 {
    height: 22.45rem !important;
    transform: none !important;
}
.values__visual {
    transform: scale(1) !important;
    height: 100% !important;
    object-fit: cover !important;
}
@media screen and (max-width: 991px) {
    .value__shape-w {
        height: auto !important;
        display: flex !important;
        flex-direction: column !important;
        gap: 2rem !important;
    }
    .value__shape01, .value__shape02, .value__shape03 {
        position: relative !important;
        width: 100% !important;
        inset: auto !important;
        height: 28rem !important;
    }
}
"""

if "Force Vizyon photo collage to always display fully opened" not in content:
    idx = content.find("/* Ensure project descriptions and cards never get clipped")
    if idx != -1:
        content = content[:idx] + vizyon_anim_fix + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Applied Vizyon collage full animation state lock.")
