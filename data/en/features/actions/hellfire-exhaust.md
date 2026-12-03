---
id: hellfire-exhaust
title_en: Hellfire Exhaust
section: features/actions
source_url: https://bg3.wiki/wiki/Hellfire_Exhaust
source_revision: 335598
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Fire damage
uids:
- Zone_SteelWatcher_Biped_ControlledCombustion
properties:
  Cost: Action
  'Damage: 6~48': 3d8 Fire + 3d8 Fire (If target is burning)
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Cone'
  - 'Creates Area: Hellfire'
---

# Hellfire Exhaust

**Hellfire Exhaust** is an action used by [Hellfire Watcher](../../creatures/hellfire-watcher.md). This ability ejects hellfire from their engines, burning targets in a cone and leaving behind Hellfire surfaces.

## Description

Vent a gout of hellfire from your engine. Any already [Burning](../../conditions/burning.md) creatures caught in the blast take an extra 3d8 [Fire](../../core-rules/damage-types/fire.md) damage.

Hellfire ignores [Resistance](../../core-rules/resistances.md) and [Immunity](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~48**: 3d8 [Fire](../../core-rules/damage-types/fire.md)+ 3d8 [Fire](../../core-rules/damage-types/fire.md) (If target is burning)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 3 m (10 ft) Cone
  - Creates Area: Hellfire

## Technical details

UID

`Zone_SteelWatcher_Biped_ControlledCombustion`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Roiling Hellfire

**[Roiling Hellfire](../../conditions/roiling-hellfire.md)**

Duration: 1 turn

- Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## Area: Hellfire

**[Hellfire](../../core-rules/surfaces/hellfire.md)**Duration: 3 turnsAoE: 3 m (10 ft) Cone Deals 6d6 Fire damage per turn that ignores [Resistances](../../core-rules/resistances.md) and [Immunities](../../core-rules/resistances.md). Type: [Surface](../../core-rules/areas.md) Condition: Roiling Hellfire **[Roiling Hellfire](../../conditions/roiling-hellfire.md)**Duration: Whilst on surface • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Used by creatures: [Hellfire Watcher](../../creatures/hellfire-watcher.md)
