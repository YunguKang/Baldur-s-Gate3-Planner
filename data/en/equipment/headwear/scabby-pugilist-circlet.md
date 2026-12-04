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

The Scabby Pugilist Circlet is a rare [Helmet](../other/headwear.md) that grants additional damage on weapon and unarmed strikes while surrounded by 2 or more foes.

Every adventuring party has at least one 'chaotic element'. In the case of one such party, this was the infamous Scabby, a barbarous goblin who was trained by monks.

## Properties

- [Helmets](../other/headwear.md)
- Rarity: Rare
- Weight: 0.5 kg (1 lb)
- Price: 120 gp / 500 gp (Honour mode only)
- UID `MAG_BarbMonk_Leather_Circlet` UUID `48920bf4-85b0-44a1-9f6a-0ad8b493fa47` Stats `MAG_BarbMonk_Leather_Circlet`

### Special

The wearer of this item gains:

- **[Martial Bravery](../../features/passive/martial-bravery.md)**: Your weapon and unarmed attacks deal an additional 2 damage while surrounded by 2 or more foes.

## Where to find

- [Rivington](../../locations/rivington.md) X: 56 Y: -120: Sold by [Mattis](../../creatures/mattis.md) near the [Requisitioned Barn](../../locations/requisitioned-barn.md) if he survives to [Act Three](../../quests/acts/act-three.md)

## Notes

*Notes included from [Martial Bravery](../../features/passive/martial-bravery.md):*

- Though not mentioned in the description, Martial Bravery also increases the damage of [Throw](../../features/actions/throw.md) attacks.

## Bugs

*Bugs included from [Martial Bravery](../../features/passive/martial-bravery.md):*

- Due to faulty exclusionary check within the `HasEnemyWithinRange()` conditional script, Martial Bravery still functions with nearby unconscious and incapacitated enemies as long as *there is at least one conscious enemy nearby* (alive and not incapacitated).
- Despite the description, two or more enemies must be within 3 m (10 ft) *of the target*, not the wearer of the circlet. This means the wearer does not need to be "surrounded" at all; they need enemies near the target of their attack.
