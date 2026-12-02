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

**Dark One's Blessing** is a passive feature unique to [The Fiend](https://bg3.wiki/wiki/The_Fiend) Warlock subclass that gives the Warlock [temporary hit points](https://bg3.wiki/wiki/Hit_points#Temporary_hit_points) when killing hostile creatures.

## Description

Whenever you reduce a hostile creature to 0 [Hit Points](https://bg3.wiki/wiki/Hit_Points), this gift from your patron grants you [Charisma](https://bg3.wiki/wiki/Charisma) modifier + [Warlock](https://bg3.wiki/wiki/Warlock) level [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

Can only have temporary hit points from one source.

## Technical details

UID

`DarkOnesBlessing`

Property flags: Highlighted

Stats functor context: `OnDamage`

## Condition: Dark One's Blessing

**[Dark One's Blessing](https://bg3.wiki/wiki/Dark_One%27s_Blessing_(condition))**

- Gained [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to its Charisma [modifier](https://bg3.wiki/wiki/Ability_Modifier) and Warlock level combined.

## How to learn

Classes:

- Class level 1: [The Fiend](https://bg3.wiki/wiki/The_Fiend)

Used by creatures:

- [Z'rell](https://bg3.wiki/wiki/Z%27rell)

## Notes

- Increasing one's Warlock level or Charisma modifier while one already has temporary hit points granted by this feature does not increase them. The increase takes effect the next time one eliminates a creature.
- Although stated in the description, it is worth noting that opponents must be killed to obtain the [temporary hit points](https://bg3.wiki/wiki/Hit_points#Temporary_hit_points) from this passive; using [Non-Lethal Damage](https://bg3.wiki/wiki/Non-Lethal_Damage) to knock out foes does not grant this benefit.

## Bugs

- The temporary hit points lack a `StackPriority` and as such are overridden by any other source of temporary hit points, even if the new source is of a lesser value such as from [Well-Liked and Well-Fortified](https://bg3.wiki/wiki/Well-Liked_and_Well-Fortified).
