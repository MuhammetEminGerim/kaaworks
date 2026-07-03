import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# The problem: body[data-theme=dark] is set to burgundy (#6B1D2F).
# The footer triggers data-theme="dark", so after the footer ends,
# the body background (burgundy) fills the remaining viewport = huge burgundy block.
# Fix: set data-theme=dark to match the footer's own background (#1b1b1b).

content = re.sub(
    r"body\[data-theme=dark\]\s*\{[^}]*\}",
    """body[data-theme=dark] {
    --color-text: #FAF5F5 !important;
    --color-background-base: #1b1b1b !important;
    --color-background-gradient: linear-gradient(180deg, #1b1b1b 0%, #1b1b1b 100%) !important;
}""",
    content
)

# Also remove any leftover footer CSS overrides - keep it minimal
content = re.sub(
    r'/\* Footer: reduce vertical spacing only \*/.*?(?=\n</style>)',
    """/* Footer: reduce vertical spacing only */
.s.is--footer {
    padding-top: 6rem !important;
    padding-bottom: 2.5rem !important;
}
.footer-w {
    grid-row-gap: 5rem !important;
}
.footer {
    grid-row-gap: 4rem !important;
}
""",
    content,
    flags=re.DOTALL
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Fixed! body[data-theme=dark] now matches footer bg (#1b1b1b). No more burgundy block below footer.")
