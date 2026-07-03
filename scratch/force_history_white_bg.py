with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Force .s.is--history background-color to pure white #FFFFFF to override Webflow's hardcoded #c5d3e2 bluish-gray
history_bg_css = """
/* Override Webflow hardcoded bluish-gray (#c5d3e2) on history section */
.s.is--history {
    background-color: #FFFFFF !important;
}
"""

if "Override Webflow hardcoded bluish-gray" not in content:
    content = content.replace("/* Background morphing theme configs */", history_bg_css + "\n/* Background morphing theme configs */")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Overrode Webflow hardcoded #c5d3e2 background on history section to pure white #FFFFFF.")
