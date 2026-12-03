---
id: corrosive-phlegm
title_en: Corrosive Phlegm
section: features/actions
source_url: https://bg3.wiki/wiki/Corrosive_Phlegm
source_revision: 440442
source_lastmod: '2026-11-28T13:27:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Acid damage
uids:
- Projectile_ToxicSpit_Bulette
properties:
  Cost: Action
  'Damage: 5~19': 2d8 + 3 Acid
  Details:
  - 'DEX Save (DC 15) (On Save: Target still takes half damage.)'
  - 'Range: 14 m (47 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Acid'
  - 'Duration: 3 turns'
---

# Corrosive Phlegm

**Corrosive Phlegm** is an action available to [bulettes](../../races/bulette.md) which coats a target and the surrounding area in acidic saliva.

## Description

Expectorate on a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 5~19**: 2d8 + 3 [Acid](../../core-rules/damage-types/acid.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15) (On Save: Target still takes half damage.)
  - Range: 14 m (47 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Acid
  - Duration: 3 turns

## Technical details

UID

`Projectile_ToxicSpit_Bulette`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Acid

**[Acid](../../core-rules/surfaces/acid-surface.md)**Duration: 3 turnsAoE: 2 m (7 ft) Radius Reduces [Armour Class](../../core-rules/armour-class.md) by 2. Type: [Surface](../../core-rules/areas.md) Condition: Acid **[Acid](../../conditions/acid-condition.md)**Duration: Whilst on surface • Reduces [Armour Class](../../core-rules/armour-class.md) by 2.

## How to learn

Used by creatures: [Bulette (creature)](../../creatures/bulette-creature.md)
