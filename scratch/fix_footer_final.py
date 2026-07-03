import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Remove ALL footer-related CSS overrides we've added over time
# 1. Remove "Footer Vertical Height Reduction & Seamless Bottom Coverage" block
content = re.sub(
    r'/\* Footer Vertical Height Reduction.*?(?=\n/\*|\n</style>)',
    '',
    content,
    flags=re.DOTALL
)

# 2. Remove "Compact Footer & 100% Solid Black Bottom Coverage" block  
content = re.sub(
    r'/\* Compact Footer.*?(?=\n</style>)',
    '',
    content,
    flags=re.DOTALL
)

# 3. Remove any orphan .s.is--cta overrides
content = re.sub(
    r'\.s\.is--cta\s*\{[^}]*\}',
    '',
    content
)

# Now add ONE clean, minimal footer height reduction rule - nothing else
footer_css = """
/* Footer: reduce vertical spacing only */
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
"""

# Insert before last </style>
idx = content.rfind("</style>")
content = content[:idx] + footer_css + "\n" + content[idx:]

# Clean up excessive blank lines
content = re.sub(r'\n{4,}', '\n\n', content)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Done! Removed all broken overrides, added single clean footer rule.")
