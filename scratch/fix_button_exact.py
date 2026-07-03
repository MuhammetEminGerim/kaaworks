import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the header button CSS with exact navbar-matching properties
content = re.sub(
    r'/\* Header button: match navbar style exactly \*/.*?\.header__cta \.button:hover \{[^}]*\}',
    """/* Header button: birebir navbar ile aynı */
.header__cta .button {
    background-color: #6B1D2F !important;
    color: #FAF5F5 !important;
    border: none !important;
    border-radius: 8rem !important;
    height: 3.8rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    font-size: 1.6rem !important;
    font-weight: 500 !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    -webkit-backdrop-filter: blur(5px) !important;
    backdrop-filter: blur(5px) !important;
    box-shadow: 0 1rem 2rem rgba(0, 0, 0, 0.15) !important;
    transition: all 0.3s ease !important;
}
.header__cta .button:hover {
    background-color: #541624 !important;
    color: #FAF5F5 !important;
    box-shadow: 0 1rem 2.5rem rgba(0, 0, 0, 0.25) !important;
    transform: translateY(-1px) !important;
}""",
    content,
    flags=re.DOTALL
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Button now has exact same properties as navbar!")
