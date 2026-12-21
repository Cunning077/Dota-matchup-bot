import json

with open('hero_tags.json', 'r') as file:
    hero_tags = json.load(file)

unique_tags = []
for hero in hero_tags:
    for tag in hero_tags[hero]:
        if tag not in unique_tags:
            unique_tags.append(tag)
print(unique_tags)
