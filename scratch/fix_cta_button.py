import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Update the existing .header__cta .button rules to match navbar exactly
content = re.sub(
    r'/\* Header button specific \*/.*?\.header__cta \.button:hover \{[^}]*\}',
    """/* Header button: match navbar style exactly */
.header__cta .button {
    background-color: #6B1D2F !important;
    color: #FAF5F5 !important;
    border-color: #6B1D2F !important;
    border-radius: 100vw !important;
    padding: 0.6rem 2rem !important;
    font-size: 1.6rem !important;
    font-weight: 500 !important;
}
.header__cta .button:hover {
    background-color: #541624 !important;
    border-color: #541624 !important;
    color: #FAF5F5 !important;
}""",
    content,
    flags=re.DOTALL
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Bize Ulaşın button now matches navbar style!")
