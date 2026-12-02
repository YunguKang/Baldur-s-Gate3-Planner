---
id: life-stealing-critical
title_en: Life Stealing Critical
section: features/passive
source_url: https://bg3.wiki/wiki/Life_Stealing_Critical
source_revision: 432788
source_lastmod: '2026-11-28T13:24:00Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_LifeStealingCritical_Passive
---

# Life Stealing Critical

**Life Stealing Critical** is a passive feature that deals extra damage on a critical hit and also gives you temporary hp.

## Description

On a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit), the target takes an extra 10 [Necrotic](https://bg3.wiki/wiki/Necrotic)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage as long as it isn't a construct or an undead. You also gain 10 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_LifeStealingCritical_Passive`

Stats functor context: `OnDamage`

## Condition: Temporary Hit Points (10)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(10))**

- Kept from death's door by a brief magical boost. Gained 10 [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points).

## How to learn

Granted by the weapons:

- [Sword of Life Stealing](https://bg3.wiki/wiki/Sword_of_Life_Stealing)

## Notes

- Despite the ambiguity of the description, only a critical hit from the Sword of Life Stealing triggers this effect; it does not trigger from attacks with other equipped weapons.

## Bugs

- The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points that have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
