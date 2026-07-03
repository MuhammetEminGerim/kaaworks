with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace all index.html# anchor references with pure # anchors
content = content.replace('href="index.html#values"', 'href="#values"')
content = content.replace('href="index.html#projects"', 'href="#projects"')
content = content.replace('href="index.html#history"', 'href="#history"')
content = content.replace('href="index.html#community"', 'href="#community"')
content = content.replace('href="index.html#architecture"', 'href="#team"')

# Ensure the architecture link text says Ekibimiz if it still said Architecture
content = content.replace('>Architecture<', '>Ekibimiz<')
content = content.replace('>architecture<', '>Ekibimiz<')

# Also update logo link if needed so it points to #hero
content = content.replace('href="index.html"', 'href="#hero"')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("All navigation link hrefs updated from index.html#... to #... cleanly.")
