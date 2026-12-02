---
id: gong-of-the-summit
title_en: Gong of the Summit
section: features/actions
source_url: https://bg3.wiki/wiki/Gong_of_the_Summit
source_revision: 371824
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Ki actions
- Sources of Thunder damage
- Bugs
uids:
- Target_Shatter_Monk
properties:
  Cost: Action + 3 Ki Points
  'Damage: 3~24': 3d8 Thunder
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# Gong of the Summit

**Gong of the Summit** is an action that allows a [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to cast their equivalent of [Shatter](https://bg3.wiki/wiki/Shatter) by expending [Ki Points](https://bg3.wiki/wiki/Ki_Point) instead of spell slots.

## Description

Damages all nearby creatures and objects. Creatures made of inorganic material such as stone have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on their [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + 3 [Ki Points](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 3~24**: 3d8 [Thunder](https://bg3.wiki/wiki/Thunder)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius

## At higher levels

At level 9 with [Improved Elemental Casting](https://bg3.wiki/wiki/Improved_Elemental_Casting), the damage increases to 4d8 [Thunder](https://bg3.wiki/wiki/Thunder).

## Technical details

UID

`Target_Shatter_Monk`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Grants:

- [Martial Arts: Bonus Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Bonus_Unarmed_Strike)

## How to learn

Classes:

- Class level 6: [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements)

## Bugs

- Unlike other Way of the Four Elements actions, this still retains its `HasVerbalComponent` SpellFlag from its parent spell [Shatter](https://bg3.wiki/wiki/Shatter) and thus cannot be used while [Silenced](https://bg3.wiki/wiki/Silenced).
