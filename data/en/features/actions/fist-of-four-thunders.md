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

**Fist of Four Thunders** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to push creatures and objects away. It is the monk equivalent of [Thunderwave](../../spells/level-1/thunderwave.md).

## Description

Release a wave of thunderous force that pushes away all creatures and objects.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Damage: 2~16**: 2d8 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage; aren't pushed back.)
  - AoE: 5 m (17 ft) Cube
  - Pushes: 8 m (27 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 3d8 [Thunder](../../core-rules/damage-types/thunder.md).

## Technical details

UID

`Zone_Thunderwave_Monk`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)

## Bugs

- This spell is missing the trigger for [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md), and will not grant its effect.
