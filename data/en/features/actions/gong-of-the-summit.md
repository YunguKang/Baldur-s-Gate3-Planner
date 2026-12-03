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

**Gong of the Summit** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to cast their equivalent of [Shatter](../../spells/level-2/shatter.md) by expending [Ki Points](../other/ki-point.md) instead of spell slots.

## Description

Damages all nearby creatures and objects. Creatures made of inorganic material such as stone have [Disadvantage](../../core-rules/advantage.md) on their [Saving Throw](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 3 [Ki Points](../other/ki-point.md)
- **Damage: 3~24**: 3d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Radius

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 4d8 [Thunder](../../core-rules/damage-types/thunder.md).

## Technical details

UID

`Target_Shatter_Monk`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## How to learn

Classes:

- Class level 6: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)

## Bugs

- Unlike other Way of the Four Elements actions, this still retains its `HasVerbalComponent` SpellFlag from its parent spell [Shatter](../../spells/level-2/shatter.md) and thus cannot be used while [Silenced](../../conditions/silenced.md).
