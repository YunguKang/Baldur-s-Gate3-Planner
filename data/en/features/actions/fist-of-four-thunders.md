---
id: fist-of-four-thunders
title_en: Fist of Four Thunders
section: features/actions
source_url: https://bg3.wiki/wiki/Fist_of_Four_Thunders
source_revision: 418552
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Ki actions
- Sources of Thunder damage
- Bugs
- Actions that push or pull
uids:
- Zone_Thunderwave_Monk
properties:
  Cost: Action + 2 Ki Points
  'Damage: 2~16': 2d8 Thunder
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still take half damage; aren''t pushed back.)'
  - 'AoE: 5 m (17 ft) Cube'
  - 'Pushes: 8 m (27 ft)'
---

# Fist of Four Thunders

**Fist of Four Thunders** is an action that allows a [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to push creatures and objects away. It is the monk equivalent of [Thunderwave](https://bg3.wiki/wiki/Thunderwave).

## Description

Release a wave of thunderous force that pushes away all creatures and objects.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + 2 [Ki Points](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 2~16**: 2d8 [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage; aren't pushed back.)
  - AoE: 5 m (17 ft) Cube
  - Pushes: 8 m (27 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](https://bg3.wiki/wiki/Improved_Elemental_Casting), the damage increases to 3d8 [Thunder](https://bg3.wiki/wiki/Thunder).

## Technical details

UID

`Zone_Thunderwave_Monk`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements)

## Bugs

- This spell is missing the trigger for [Martial Arts: Bonus Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Bonus_Unarmed_Strike), and will not grant its effect.
