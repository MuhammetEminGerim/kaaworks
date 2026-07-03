with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

import re

# We will locate the style block and add the footer height/padding reduction overrides inside it.
# Let's check what is already in our custom style tag and insert the footer overrides.

footer_height_css = """
/* Footer height reductions (Bayağı azaltılmış yükseklikler) */
.s.is--footer {
    padding-top: 3rem !important;
    padding-bottom: 2rem !important;
    min-height: auto !important;
}
.footer-w {
    padding-top: 1rem !important;
    padding-bottom: 1rem !important;
    min-height: auto !important;
}
.w-layout-grid.footer {
    row-gap: 1.5rem !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
}
.social-w, .raise-w, .footer__form-w {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
}
.footer__legal-w {
    margin-top: 2rem !important;
    padding-top: 1.5rem !important;
}
.footer__fields {
    margin-top: 1rem !important;
}
.field-w {
    margin-bottom: 0.8rem !important;
}
"""

# Let's insert this CSS before the closing </style> tag of the KAA Works overrides
if "</style>" in content:
    # Find the overrides block and insert the footer overrides right before </style>
    content = content.replace("</style>", footer_height_css + "</style>", 1) # only replace the first occurrence (which is ours in the head)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Footer height successfully reduced in CSS overrides!")
