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

**Pluck Soul** is a special class action available to the [Feeble Spectre](../../creatures/feeble-spectre.md) and the [Mundane Spectre](../../creatures/mundane-spectre.md).

## Description

Pull your warlock's enemy towards you up to 5 m (17 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: 1d6 + Summoner's Charisma modifier [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## Technical details

UID

`Target_SoulPluck_Specter`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CannotTargetItems, CannotTargetTerrain, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Used by creatures: [Feeble Spectre](../../creatures/feeble-spectre.md) and [Mundane Spectre](../../creatures/mundane-spectre.md)

## Notes

- The save for this attack uses the spectre's spell save DC, not the warlock's. It is based on the spectre's Charisma, which is fixed at 11.
