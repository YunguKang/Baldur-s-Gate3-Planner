---
id: immolating-gaze
title_en: Immolating Gaze
section: features/actions
source_url: https://bg3.wiki/wiki/Immolating_Gaze
source_revision: 361243
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Target_MAG_Legendary_ImmolatingGaze
properties:
  Cost: Action
  'Damage: 2~16': 2d8 Fire
  Details:
  - 'INT Save (Spell save DC) (On Save: Target still takes half damage.)'
  - 'Range: 9 m (30 ft)'
  - 'Recharge: Short rest'
---

# Immolating Gaze

**Immolating Gaze** is a class action granted by the [Helldusk Helmet](https://bg3.wiki/wiki/Helldusk_Helmet) that deals fire damage and potentially frightens the target.

## Description

Sear and [Frighten](https://bg3.wiki/wiki/Fearful) a target with nothing but your glower.

You deal an additional 2d8 [Fire](https://bg3.wiki/wiki/Fire) damage against [Burning](https://bg3.wiki/wiki/Burning) creatures.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~16**: 2d8 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target still takes half damage.)
  - Range: 9 m (30 ft)
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)

## Technical details

UID

`Target_MAG_Legendary_ImmolatingGaze`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Fearful

**[Fearful](https://bg3.wiki/wiki/Fearful)**

Duration: 3 turns

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll).
- It must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to shake off this effect if they end their turn out of sight from their source of fear.

## How to learn

Granted by items:

- [Helldusk Helmet](https://bg3.wiki/wiki/Helldusk_Helmet)

## Notes

- This ability is not affected by effects providing advantage or disadvantage on saving throws against being [Frightened](https://bg3.wiki/wiki/Frightened), such as [Countercharm](https://bg3.wiki/wiki/Countercharm) or [Shield of the Undevout](https://bg3.wiki/wiki/Shield_of_the_Undevout).

## Bugs

- The additional damage against [Burning](https://bg3.wiki/wiki/Burning) creatures only applies on a successful saving throw in which case it deals (4d8)/2 [Fire](https://bg3.wiki/wiki/Fire) damage. On a failed save, the damage is still 2d8 [Fire](https://bg3.wiki/wiki/Fire).
