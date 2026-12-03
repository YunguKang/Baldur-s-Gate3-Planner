---
id: bolt-of-celestial-light
title_en: Bolt of Celestial Light
section: features/actions
source_url: https://bg3.wiki/wiki/Bolt_of_Celestial_Light
source_revision: 397259
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Wisdom saving throws
- Ranged weapon attacks
- Actions
- Sources of Piercing damage
- Sources of Radiant damage
- Bugs
uids:
- Projectile_MAG_Victory_Longbow_RoaringShot
properties:
  Cost: Action
  'Damage: 1~8 + modifiers': Normal weapon damage + Proficiency bonus Piercing + 1d8 Radiant
  Details:
  - Ranged Weapon Attack Roll
  - WIS Save (Spell save DC)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - 'Duration: 10 turns'
---

# Bolt of Celestial Light

**Bolt of Celestial Light** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Gontr Mael](../../equipment/weapons/gontr-mael.md).

## Description

[Frighten](../../conditions/frightened.md) your target with intimidating arrows. After attacking, ranged weapon attacks made by Gontr Mael deal an additional 1d4 [Radiant](../../core-rules/damage-types/radiant.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 1d8 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: 10 turns

## Technical details

UID

`Projectile_MAG_Victory_Longbow_RoaringShot`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## Condition: Ever Radiant

**[Ever Radiant](../../conditions/ever-radiant.md)**

Duration: 10 turns

- Deals an additional 1d4 [Radiant](../../core-rules/damage-types/radiant.md).

## How to learn

Granted by items:

- [Gontr Mael](../../equipment/weapons/gontr-mael.md)

## Notes

- The 10 round buff is triggered regardless if the weapon action hits or misses.
- This weapon action can still be used even if the wielder is not proficient with Longbows.

## Bugs

- This action does not use Superiority Dice at any time, contrary to the in-game tooltip stating "On Miss: Does not spend Superiority Dice."
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).
