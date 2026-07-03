import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Find all section tags and their IDs
sections = re.findall(r'<section\s+[^>]*id="([^"]+)"[^>]*>', content)
print("Sections found:")
for s in sections:
    print(f" - id: {s}")

# Find any form or contact elements
forms = re.findall(r'<form\s+[^>]*id="([^"]+)"[^>]*>', content)
print("\nForms found:")
for form in forms:
    print(f" - id: {form}")

# Find other elements with contact in ID
contacts = re.findall(r'<[^>]*id="([^"]*contact[^"]*)"[^>]*>', content, re.IGNORECASE)
print("\nContact elements found:")
for c in contacts:
    print(f" - id: {c}")
