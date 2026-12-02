---
id: dark-ones-blessing
title_en: Dark One's Blessing
section: features/passive
source_url: https://bg3.wiki/wiki/Dark_One's_Blessing
source_revision: 441855
source_lastmod: '2026-11-28T13:22:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
uids:
- DarkOnesBlessing
---

# Dark One's Blessing

**Dark One's Blessing** is a passive feature unique to [The Fiend](../../classes/subclasses/the-fiend.md) Warlock subclass that gives the Warlock [temporary hit points](../../core-rules/hit-points.md) when killing hostile creatures.

## Description

Whenever you reduce a hostile creature to 0 [Hit Points](../../core-rules/hit-points.md), this gift from your patron grants you [Charisma](../../core-rules/abilities/charisma.md) modifier + [Warlock](../../classes/warlock.md) level [temporary hit points](../../core-rules/hit-points.md).

Can only have temporary hit points from one source.

## Technical details

UID

`DarkOnesBlessing`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Dark One's Blessing

**[Dark One's Blessing](https://bg3.wiki/wiki/Dark_One's_Blessing_(condition))**

- Gained [temporary hit points](../../core-rules/hit-points.md) equal to its Charisma [modifier](../../core-rules/abilities.md) and Warlock level combined.

## How to learn

Classes:

- Class level 1: [The Fiend](../../classes/subclasses/the-fiend.md)

Used by creatures:

- [Z'rell](../../creatures/zrell.md)

## Notes

- Increasing one's Warlock level or Charisma modifier while one already has temporary hit points granted by this feature does not increase them. The increase takes effect the next time one eliminates a creature.
- Although stated in the description, it is worth noting that opponents must be killed to obtain the [temporary hit points](../../core-rules/hit-points.md) from this passive; using [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage) to knock out foes does not grant this benefit.

## Bugs

- The temporary hit points lack a `StackPriority` and as such are overridden by any other source of temporary hit points, even if the new source is of a lesser value such as from [Well-Liked and Well-Fortified](well-liked-and-well-fortified.md).
