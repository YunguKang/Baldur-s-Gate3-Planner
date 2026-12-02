---
id: martial-bravery
title_en: Martial Bravery
section: features/passive
source_url: https://bg3.wiki/wiki/Martial_Bravery
source_revision: 432836
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_MartialBravery_Passive
---

# Martial Bravery

**Martial Bravery** is a passive feature that grants the wearer increased damage when surrounded by 2 or more enemies.

## Description

Your weapon and unarmed attacks deal an additional 2 damage while surrounded by 2 or more foes.

## Technical details

UID

`MAG_MartialBravery_Passive`

## How to learn

Granted by the equipment:

- [Scabby Pugilist Circlet](https://bg3.wiki/wiki/Scabby_Pugilist_Circlet)

## Notes

- Though not mentioned in the description, Martial Bravery also increases the damage of [Throw](https://bg3.wiki/wiki/Throw) attacks.

## Bugs

- Due to faulty exclusionary check within the `HasEnemyWithinRange()` conditional script, Martial Bravery still functions with nearby unconscious and incapacitated enemies as long as *there is at least one conscious enemy nearby* (alive and not incapacitated).
- Despite the description, two or more enemies must be within 3 m (10 ft) *of the target*, not the wearer of the circlet. This means the wearer does not need to be "surrounded" at all; they need enemies near the target of their attack.
