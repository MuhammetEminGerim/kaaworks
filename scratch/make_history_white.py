with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace data-theme="blue" with data-theme="white" on history section
content = content.replace('<section id="history" data-scroll="" data-theme="blue"', '<section id="history" data-scroll="" data-theme="white"')

# Also let's check if any other occurrence of data-theme="blue" exists
content = content.replace('data-theme="blue"', 'data-theme="white"')

# Also ensure any text inside #history stays crisp and readable on white background
history_white_css = """
/* Ensure history section text stays crisp and clean on white background */
body[data-theme=white] .is--history .section__subtitle,
body[data-theme=white] .is--history p,
body[data-theme=white] .is--history div {
    color: inherit;
}
"""

if "Ensure history section text stays crisp" not in content:
    content = content.replace("/* Background morphing theme configs */", history_white_css + "\n/* Background morphing theme configs */")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Changed history section theme from blue to pure white.")
