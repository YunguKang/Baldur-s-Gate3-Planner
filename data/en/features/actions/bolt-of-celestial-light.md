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

**Bolt of Celestial Light** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Gontr Mael](https://bg3.wiki/wiki/Gontr_Mael).

## Description

[Frighten](https://bg3.wiki/wiki/Frightened) your target with intimidating arrows. After attacking, ranged weapon attacks made by Gontr Mael deal an additional 1d4 [Radiant](https://bg3.wiki/wiki/Radiant) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~8 + modifiers**: Normal weapon damage+ [Proficiency bonus](https://bg3.wiki/wiki/Proficiency_bonus) [Piercing](https://bg3.wiki/wiki/Piercing)+ 1d8 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Duration: 10 turns

## Technical details

UID

`Projectile_MAG_Victory_Longbow_RoaringShot`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Frightened

**[Frightened](https://bg3.wiki/wiki/Frightened)**

Duration: 2 turns

[WIS](https://bg3.wiki/wiki/Wisdom) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC))

- Cannot move. Frightened entities also have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).

## Condition: Ever Radiant

**[Ever Radiant](https://bg3.wiki/wiki/Ever_Radiant)**

Duration: 10 turns

- Deals an additional 1d4 [Radiant](https://bg3.wiki/wiki/Radiant).

## How to learn

Granted by items:

- [Gontr Mael](https://bg3.wiki/wiki/Gontr_Mael)

## Notes

- The 10 round buff is triggered regardless if the weapon action hits or misses.
- This weapon action can still be used even if the wielder is not proficient with Longbows.

## Bugs

- This action does not use Superiority Dice at any time, contrary to the in-game tooltip stating "On Miss: Does not spend Superiority Dice."
- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy).
