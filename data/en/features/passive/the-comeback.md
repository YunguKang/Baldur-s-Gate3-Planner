---
id: the-comeback
title_en: The Comeback
section: features/passive
source_url: https://bg3.wiki/wiki/The_Comeback
source_revision: 433337
source_lastmod: '2026-11-28T13:24:39Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Healer_TempHPOnHeal_Passive
---

# The Comeback

**The Comeback** is a passive feature that grants a creature temporary HP when you heal them.

## Description

When the wearer heals a target, it gains an additional 3 [temporary hit points](../../core-rules/hit-points.md).

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_Healer_TempHPOnHeal_Passive`

Stats functor context: `OnHeal`

## Condition: Temporary Hit Points (3)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(3))**

- Kept from death's door by a brief magical boost. Gained 3 [temporary hit points](../../core-rules/hit-points.md).

## How to learn

Granted by the equipment:

- [Boots of Aid and Comfort](../../equipment/footwear/boots-of-aid-and-comfort.md)

## Notes

- The target of the healing, not the healer, gets the temporary hit points from **The Comeback**.
- Healing multiple creatures at the same time (e.g. via [Mass Healing Word](../../spells/level-3/mass-healing-word.md)) will grant temporary hit points to all of them.
- Taking a [Short Rest](../../core-rules/resting.md) counts as healing oneself and grants the temporary hit points to the wearer, but not to other characters benefiting from the same short rest.
- The temporary hit points will still be granted if the wearer directs a healing effect at a target that's already at full hit points. However, they will *not* be granted if the target can't be healed for some *other* reason, such as being under the effect of [Bone Chill](../../spells/level-0/bone-chill.md).
