---
id: scabby-pugilist-circlet
title_en: Scabby Pugilist Circlet
section: equipment/headwear
source_url: https://bg3.wiki/wiki/Scabby_Pugilist_Circlet
source_revision: 422656
source_lastmod: '2026-11-17T11:51:50Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Helmets
- Rare items
- Unarmed set
uids:
- MAG_BarbMonk_Leather_Circlet
- 48920bf4-85b0-44a1-9f6a-0ad8b493fa47
- MAG_BarbMonk_Leather_Circlet
---

# Scabby Pugilist Circlet

The Scabby Pugilist Circlet is a rare [Helmet](https://bg3.wiki/wiki/Headwear) that grants additional damage on weapon and unarmed strikes while surrounded by 2 or more foes.

Every adventuring party has at least one 'chaotic element'. In the case of one such party, this was the infamous Scabby, a barbarous goblin who was trained by monks.

## Properties

- [Helmets](https://bg3.wiki/wiki/Helmets)
- Rarity: Rare
- Weight: 0.5 kg (1 lb)
- Price: 120 gp / 500 gpHHonour
- UID `MAG_BarbMonk_Leather_Circlet` UUID `48920bf4-85b0-44a1-9f6a-0ad8b493fa47` Stats `MAG_BarbMonk_Leather_Circlet`

### Special

The wearer of this item gains:

- **[Martial Bravery](https://bg3.wiki/wiki/Martial_Bravery)**: Your weapon and unarmed attacks deal an additional 2 damage while surrounded by 2 or more foes.

## Where to find

- [Rivington](https://bg3.wiki/wiki/Rivington) X: 56 Y: -120: Sold by [Mattis](https://bg3.wiki/wiki/Mattis) near the [Requisitioned Barn](https://bg3.wiki/wiki/Requisitioned_Barn) if he survives to [Act Three](https://bg3.wiki/wiki/Act_Three)

## Notes

*Notes included from [Martial Bravery](https://bg3.wiki/wiki/Martial_Bravery):*

- Though not mentioned in the description, Martial Bravery also increases the damage of [Throw](https://bg3.wiki/wiki/Throw) attacks.

## Bugs

*Bugs included from [Martial Bravery](https://bg3.wiki/wiki/Martial_Bravery):*

- Due to faulty exclusionary check within the `HasEnemyWithinRange()` conditional script, Martial Bravery still functions with nearby unconscious and incapacitated enemies as long as *there is at least one conscious enemy nearby* (alive and not incapacitated).
- Despite the description, two or more enemies must be within 3 m (10 ft) *of the target*, not the wearer of the circlet. This means the wearer does not need to be "surrounded" at all; they need enemies near the target of their attack.
