---
id: coldbrim-chill
title_en: Coldbrim Chill
section: features/passive
source_url: https://bg3.wiki/wiki/Coldbrim_Chill
source_revision: 432183
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Frost_GenerateFrostOnStatusApply_Hat_Passive
properties:
  _: 'Recharge: Per turn'
---

# Coldbrim Chill

**Coldbrim Chill** is a passive feature that chills the wearer's target whenever they apply a condition.

## Description

Once per turn, any condition inflicted on a target, also applies 2 turns of [Encrusted with Frost](https://bg3.wiki/wiki/Encrusted_with_Frost).*[See: Bugs]*

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_Frost_GenerateFrostOnStatusApply_Hat_Passive`

Property flags: OncePerTurn

Stats functor context: `OnStatusApply`

## Condition: Encrusted with Frost

**[Encrusted with Frost](https://bg3.wiki/wiki/Encrusted_with_Frost)**

Duration: 2 turns

- Affected entity has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- When there are 7 or more turns remaining, the entity must succeed a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 12 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or take 1d4 [Cold](https://bg3.wiki/wiki/Cold)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) and become [Frozen](https://bg3.wiki/wiki/Frozen). On a successful save, it only takes half damage. Afterward, the frost sloughs away.
- Removed by [Burning](https://bg3.wiki/wiki/Burning).

## How to learn

Granted by the equipment:

- [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat)

## Notes

- Coldbrim Chill only affects a single target per turn. This means that an area of effect spell, like [Hypnotic Pattern](https://bg3.wiki/wiki/Hypnotic_Pattern), only applies to the first target hit and only once that turn, not to all targets.
  - Applying [Encrusted with Frost](https://bg3.wiki/wiki/Encrusted_with_Frost) to a target is specifically excluded from conditions that trigger this passive.

## Bugs

- Coldbrim Chill triggers under many circumstances where it appears it should not, due to hidden technical conditions, such as when a ranged weapon attack misses, when [Sanctuary](https://bg3.wiki/wiki/Sanctuary) is cast near enemies, or when revealing an invisible enemy with [See Invisibility](https://bg3.wiki/wiki/See_Invisibility).
