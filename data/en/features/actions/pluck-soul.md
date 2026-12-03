---
id: pluck-soul
title_en: Pluck Soul
section: features/actions
source_url: https://bg3.wiki/wiki/Pluck_Soul
source_revision: 388784
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Patch 8 content
uids:
- Target_SoulPluck_Specter
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': 1d6 + Summoner's Charisma modifier Necrotic
  Details:
  - CON Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Pluck Soul

**Pluck Soul** is a special class action available to the [Feeble Spectre](https://bg3.wiki/wiki/Feeble_Spectre) and the [Mundane Spectre](https://bg3.wiki/wiki/Mundane_Spectre).

## Description

Pull your warlock's enemy towards you up to 5 m (17 ft).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6 + modifiers**: 1d6 + Summoner's Charisma modifier [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)

## Technical details

UID

`Target_SoulPluck_Specter`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CannotTargetItems, CannotTargetTerrain, [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## How to learn

Used by creatures: [Feeble Spectre](https://bg3.wiki/wiki/Feeble_Spectre) and [Mundane Spectre](https://bg3.wiki/wiki/Mundane_Spectre)

## Notes

- The save for this attack uses the spectre's spell save DC, not the warlock's. It is based on the spectre's Charisma, which is fixed at 11.
