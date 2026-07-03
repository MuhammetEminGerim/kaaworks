html_path = r"c:\Users\emin\Desktop\serat\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

import re

# We will replace the entire footer block with our ultra-compact, sleek horizontal bar footer.
ultra_compact_footer = """
<footer data-scroll-call="toggleColorTheme, Scroll" data-scroll="" data-theme="dark" data-scroll-repeat="" data-scroll-offset="90%, 0%" class="s is--footer" style="padding: 2.5rem 0 !important; min-height: auto !important; height: auto !important; background-color: #0B192C !important;">
    <div class="c" style="max-width: 1200px; margin: 0 auto; padding: 0 2rem;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1.5rem; width: 100%;">
            <!-- Left: Brand Logo & Copyright -->
            <div style="display: flex; align-items: center; gap: 2rem; flex-wrap: wrap;">
                <div style="font-family: 'Syne', sans-serif; font-weight: 800; font-size: 1.8rem; color: #FAF5F5; letter-spacing: 1px;">◸ KAA WORKS</div>
                <div style="font-size: 1.2rem; opacity: 0.5; color: #FAF5F5; font-weight: 400;">© 2026 Tüm Hakları Saklıdır.</div>
            </div>
            
            <!-- Right: Social Links -->
            <div style="display: flex; gap: 2.5rem;">
                <a href="https://www.instagram.com/kaaworks" target="_blank" style="font-size: 1.3rem; text-decoration: none; color: #FAF5F5; opacity: 0.6; transition: opacity 0.3s; font-weight: 500;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.6'">Instagram</a>
                <a href="https://www.linkedin.com/company/kaaworks" target="_blank" style="font-size: 1.3rem; text-decoration: none; color: #FAF5F5; opacity: 0.6; transition: opacity 0.3s; font-weight: 500;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.6'">LinkedIn</a>
                <a href="https://x.com/kaaworks" target="_blank" style="font-size: 1.3rem; text-decoration: none; color: #FAF5F5; opacity: 0.6; transition: opacity 0.3s; font-weight: 500;" onmouseover="this.style.opacity='1'" onmouseout="this.style.opacity='0.6'">X</a>
            </div>
        </div>
    </div>
</footer>
"""

# Replace the footer block
content = re.sub(r'<footer.*?>.*?</footer>', ultra_compact_footer, content, flags=re.DOTALL)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Footer replaced with ultra-compact horizontal design successfully!")
