with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Fix missing </section> before <section id="history"
bad_close = "</div></div><section id=\"history\""
good_close = "</div></div></section>\n<section id=\"history\""

if bad_close in content:
    content = content.replace(bad_close, good_close)
    print("Fixed missing </section> tag!")
else:
    # Let's search with regex or string find around section id="history"
    idx = content.find('<section id="history"')
    if idx != -1:
        # Check if </section> is in the 20 chars before idx
        before = content[max(0, idx-30):idx]
        if "</section>" not in before:
            content = content[:idx] + "</section>\n" + content[idx:]
            print("Inserted </section> right before section history!")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
