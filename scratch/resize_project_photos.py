with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace card width and image height with slightly smaller, elegant dimensions
content = content.replace(""".projects__item {
    flex: 0 0 36rem !important;
    width: 36rem !important;
}""", """.projects__item {
    flex: 0 0 30rem !important;
    width: 30rem !important;
}""")

content = content.replace(""".projects__visual-w {
    width: 100% !important;
    height: 48rem !important;""", """.projects__visual-w {
    width: 100% !important;
    height: 38rem !important;""")

# Also adjust title font size slightly to match smaller card proportion perfectly
content = content.replace(""".projects__title {
    font-size: 2.2rem !important;
    font-weight: 500 !important;
    margin-top: 1.8rem !important;
    line-height: 1.3 !important;
}""", """.projects__title {
    font-size: 2rem !important;
    font-weight: 500 !important;
    margin-top: 1.5rem !important;
    line-height: 1.3 !important;
}""")

# Adjust arrow scroll distance from 392 to 332 (300px card + 32px gap)
content = content.replace("slider.scrollBy({ left: -392, behavior: 'smooth' });", "slider.scrollBy({ left: -332, behavior: 'smooth' });")
content = content.replace("slider.scrollBy({ left: 392, behavior: 'smooth' });", "slider.scrollBy({ left: 332, behavior: 'smooth' });")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated photo sizes to be slightly smaller and elegant.")
