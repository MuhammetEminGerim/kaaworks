with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Translate Sergiler & Etkinlikler copy
content = content.replace("Our Sergiler<br/>and Etkinlikler", "Sergiler &amp;<br/>Etkinlikler")
content = content.replace("Our Sergiler", "Sergiler")
content = content.replace("Stay up to date with the latest announcements, milestones, and stories shaping KAA Works.", "Karaköy stüdyomuzda gerçekleşen mimari söyleşileri, atölye çalışmalarını ve güncel sergi duyurularımızı takip edin.")

# 2. Add padding and min-height override for .s.is--community
comm_fix_css = """/* Ensure Sergiler section fills viewport cleanly so Ekibimiz does not peek from below */
.s.is--community {
    padding-bottom: 22rem !important;
    min-height: 94vh !important;
}
"""

if "Ensure Sergiler section fills viewport cleanly" not in content:
    idx = content.find("/* Architectural What We Do / Studio Section Styles")
    if idx != -1:
        content = content[:idx] + comm_fix_css + "\n" + content[idx:]

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated Sergiler copy and expanded bottom padding to prevent bottom section overflow.")
