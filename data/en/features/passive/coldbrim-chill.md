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

Once per turn, any condition inflicted on a target, also applies 2 turns of [Encrusted with Frost](../../conditions/encrusted-with-frost.md).*[See: Bugs]*

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_Frost_GenerateFrostOnStatusApply_Hat_Passive`

Property flags: OncePerTurn

Stats functor context: `OnStatusApply`

## Condition: Encrusted with Frost

**[Encrusted with Frost](../../conditions/encrusted-with-frost.md)**

Duration: 2 turns

- Affected entity has [Disadvantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- When there are 7 or more turns remaining, the entity must succeed a [DC](../../core-rules/dice-rolls.md) 12 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or take 1d4 [Cold](../../core-rules/damage-types/cold.md)[DRS](../../core-rules/damage-mechanics.md) and become [Frozen](../../conditions/frozen.md). On a successful save, it only takes half damage. Afterward, the frost sloughs away.
- Removed by [Burning](../../conditions/burning.md).

## How to learn

Granted by the equipment:

- [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md)

## Notes

- Coldbrim Chill only affects a single target per turn. This means that an area of effect spell, like [Hypnotic Pattern](../../spells/level-3/hypnotic-pattern.md), only applies to the first target hit and only once that turn, not to all targets.
  - Applying [Encrusted with Frost](../../conditions/encrusted-with-frost.md) to a target is specifically excluded from conditions that trigger this passive.

## Bugs

- Coldbrim Chill triggers under many circumstances where it appears it should not, due to hidden technical conditions, such as when a ranged weapon attack misses, when [Sanctuary](../../spells/level-1/sanctuary.md) is cast near enemies, or when revealing an invisible enemy with [See Invisibility](../../spells/level-2/see-invisibility.md).
