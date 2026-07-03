with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

gl_fix_css = """/* Force Three.js WebGL canvas to be fixed background so it never adds scrollable black space */
canvas.gl, .gl {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    z-index: -1 !important;
    pointer-events: none !important;
}
"""

if "canvas.gl, .gl {" not in content:
    # Inject into style tag
    idx = content.find("/* 10/10 Ultra-Slim")
    if idx != -1:
        content = content[:idx] + gl_fix_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Added fixed position rule for .gl canvas to eliminate bottom black space.")
