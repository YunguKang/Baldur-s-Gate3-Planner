---
id: dip
title_en: Dip
section: features/actions
source_url: https://bg3.wiki/wiki/Dip
source_revision: 383379
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
- Common actions
uids:
- Target_Dip
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Dippable surface or Burning object'
---

# Dip

**Dip** is a common [bonus action](../../core-rules/resources.md) that allows the user to dip their weapons into a [surface](../../core-rules/surfaces/surfaces.md), causing them to deal extra damage.

## Description

Dip a weapon into a surface to alter the surface or enhance the weapon. If you are dual-wielding, you dip both weapons.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: 3 m (10 ft)
  - Targets: Dippable surface or [Burning](../../conditions/burning.md) object

## Technical details

UID

`Target_Dip`

Spell flags

[Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag)), TargetClosestEqualGroundSurface

## Condition: Dipped in Fire

**[Dipped in Fire](https://bg3.wiki/wiki/Dipped_in_Fire)**

Duration: 3 turns

- Weapon deals additional 1d4 [Fire](../../core-rules/damage-types/fire.md) damage.

## Condition: Coated in Toxin

**[Coated in Toxin](https://bg3.wiki/wiki/Coated_in_Toxin)**

Duration: 10 turns

- Targets take 1d4 [Poison](../../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 11 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Condition: Coated in Serpent Venom Toxin

**[Coated in Serpent Venom Toxin](https://bg3.wiki/wiki/Coated_in_Serpent_Venom_Toxin)**

Duration: 10 turns

- Targets take 1d6 [Poison](../../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Condition: Coated in Wyvern Toxin

**[Coated in Wyvern Toxin](https://bg3.wiki/wiki/Coated_in_Wyvern_Toxin)**

Duration: 10 turns

- Targets take 1d8 [Poison](../../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 15 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Condition: Coated in Purple Worm Toxin

**[Coated in Purple Worm Toxin](https://bg3.wiki/wiki/Coated_in_Purple_Worm_Toxin)**

Duration: 10 turns

- Targets take 1d10 [Poison](../../core-rules/damage-types/poison.md) damage at the end of their next turn, unless they succeed a [DC](../../core-rules/dice-rolls.md) 19 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md).

## Notes

- The following surfaces allow dipping:
  - [Fire](../../core-rules/surfaces/fire-surface.md), [Hellfire](../../core-rules/surfaces/hellfire.md), or a [Burning](../../conditions/burning.md) object or creature - [Dipped in Fire](https://bg3.wiki/wiki/Dipped_in_Fire) for 3 turns
  - [Simple Toxin](https://bg3.wiki/wiki/Simple_Toxin_(surface)) - [Coated in Toxin](https://bg3.wiki/wiki/Coated_in_Toxin) for 10 turns
  - [Serpent Venom](https://bg3.wiki/wiki/Serpent_Venom) - [Coated in Serpent Venom Toxin](https://bg3.wiki/wiki/Coated_in_Serpent_Venom_Toxin) for 10 turns
  - [Wyvern Poison](https://bg3.wiki/wiki/Wyvern_Poison_(surface)) - [Coated in Wyvern Toxin](https://bg3.wiki/wiki/Coated_in_Wyvern_Toxin) for 10 turns
  - [Purple Worm Poison](https://bg3.wiki/wiki/Purple_Worm_Poison) - [Coated in Purple Worm Toxin](https://bg3.wiki/wiki/Coated_in_Purple_Worm_Toxin) for 10 turns
  - [Water](../../core-rules/surfaces/water-surface.md) - Washes off existing coating
- Any other surface such as [Electrified Water](../../core-rules/surfaces/electrified-water.md) or [Holy Fire](https://bg3.wiki/wiki/Holy_Fire) are not dippable.
- Despite the tooltip description stating you can use the Dip ability to "alter the surface", this does not appear to be possible with any surfaces currently implemented.
- The effect of dipping is similar to [Coatings](../../items/consumables/coatings.md) and mutually exclusive with them.
- Some [Coatings](../../items/consumables/coatings.md) can be thrown on the ground to make a [surface](../../core-rules/surfaces/surfaces.md). This surface will persist between [Long Rests](../../core-rules/resting.md)
  - Dipping your weapon in the surface will give the coating effect.
- Weapons can be dipped into any object with the [Burning](../../conditions/burning.md) condition, including torches, candles, and burning party members. A character can carry burning objects such as torches, and drop them on the ground (which does not spend actions or bonus actions) just before dipping.

## Bugs

- Weapons can be dipped into a [Flaming Sphere](../../creatures/flaming-sphere-creature.md) *only* if it was created by a non-upcasted [Flaming Sphere](../../spells/level-2/flaming-sphere.md) spell.
