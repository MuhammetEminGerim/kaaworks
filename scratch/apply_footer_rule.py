with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

rule = """
/* Compact Footer & 100% Solid Black Bottom Coverage */
.s.is--footer {
    padding-top: 5rem !important;
    padding-bottom: 3rem !important;
    position: relative !important;
    background-color: #1b1b1b !important;
}
.s.is--footer::after {
    content: "" !important;
    position: absolute !important;
    top: 0 !important;
    left: 0 !important;
    width: 100% !important;
    height: 300vh !important;
    background-color: #1b1b1b !important;
    z-index: -1 !important;
}
.footer-w {
    grid-row-gap: 4.5rem !important;
}
.footer {
    grid-row-gap: 3.5rem !important;
}
@media (max-width: 767px) {
    .s.is--footer {
        padding-top: 3.5rem !important;
    }
    .footer-w, .footer {
        grid-row-gap: 2.5rem !important;
    }
}
"""

idx = content.rfind("</style>")
content = content[:idx] + rule + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully applied compact footer and ::after coverage rule!")
