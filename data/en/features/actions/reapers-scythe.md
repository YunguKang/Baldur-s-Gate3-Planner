---
id: reapers-scythe
title_en: Reaper's Scythe
section: features/actions
source_url: https://bg3.wiki/wiki/Reaper's_Scythe
source_revision: 340908
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee weapon attacks
- Actions
- Sources of Slashing damage
- Sources of Necrotic damage
- Actions that push or pull
uids:
- Zone_Cleave_Apostle
properties:
  Cost: Action
  'Damage: 5~42 + modifiers': 2d12 + Strength modifier Slashing + 3d6 Necrotic
  Details:
  - Melee Weapon Attack Roll
  - STR Save (DC 18)
  - 'AoE: 5 m (17 ft) Cone'
  - 'Pushes: 4 m (13 ft)'
  - 'Recharge: Per turn'
---

# Reaper's Scythe

**Reaper's Scythe** is an attack used by the [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md). This ability causes him to swing his scythe in a large arc, damage and possibly knocking back every creature in its radius.

## Description

Swing your weapon in a large arc that knocks targets back 4 m (13 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 5~42 + modifiers**: 2d12 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)
  - AoE: 5 m (17 ft) Cone
  - Pushes: 4 m (13 ft)
  - Recharge: Per turn

## Technical details

UID

`Zone_Cleave_Apostle`

Spell flags

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Apostle of Myrkul](../../creatures/apostle-of-myrkul.md)

## Notes

- This attack sweeps across a 120° arc.
- In Patch 5, the DC increased from 17 to 18 and the Necrotic damage increased from a 3d4 [Necrotic](../../core-rules/damage-types/necrotic.md) to 3d6 [Necrotic](../../core-rules/damage-types/necrotic.md).
