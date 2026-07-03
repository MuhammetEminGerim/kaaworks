with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Fix Values to Vizyon
content = content.replace('>Values<', '>Vizyon<')

# Add Ekibimiz item into header__list right before </ul>
sergiler_item = '<li class="header__item"><a href="#community" data-anchors-nav="link" aria-label="community" role="button" class="header_link w-inline-block"><div nav__item="">Sergiler</div></a></li>'
team_item = sergiler_item + '<li class="header__item"><a href="#team" data-anchors-nav="link" aria-label="team" role="button" class="header_link w-inline-block"><div nav__item="">Ekibimiz</div></a></li>'

if 'aria-label="team"' not in content:
    content = content.replace(sergiler_item, team_item)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated Values to Vizyon and added Ekibimiz cleanly to menu.")
