import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add rock-solid desktop grid layout locking for .header and its children so .header__nav NEVER shifts position after button clicks/scrolling
old_nav_css = r'/\* Header Nav: Bordo bg, white text \*/'

locked_header_css = """/* Header layout locking (prevents grid shift when scrolling or clicking buttons) */
@media screen and (min-width: 992px) {
    .header {
        display: grid !important;
        grid-template-columns: 1fr auto 1fr !important;
        align-items: center !important;
        width: 100% !important;
    }
    .header > .header__logo {
        grid-column: 1 / 2 !important;
        justify-self: start !important;
    }
    .header > .header__nav {
        grid-column: 2 / 3 !important;
        justify-self: center !important;
        margin: 0 auto !important;
    }
    .header > .header__cta {
        grid-column: 3 / 4 !important;
        justify-self: end !important;
    }
    .header > .burger-w,
    .header > .burger__bg,
    .header > .header__footer-w {
        display: none !important;
    }
}

/* Header Nav: Bordo bg, white text */"""

if "Header layout locking" not in content:
    content = content.replace("/* Header Nav: Bordo bg, white text */", locked_header_css, 1)

# 2. Prevent conflicting double-scroll trigger on links handled by Clearwater (data-anchors-nav="link")
content = content.replace("const links = document.querySelectorAll('a[href^=\"#\"]');", "const links = document.querySelectorAll('a[href^=\"#\"]:not([data-anchors-nav=\"link\"])');")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated grid locking and anchor selector successfully.")
