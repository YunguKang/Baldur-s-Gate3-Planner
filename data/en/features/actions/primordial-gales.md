---
id: primordial-gales
title_en: Primordial Gales
section: features/actions
source_url: https://bg3.wiki/wiki/Primordial_Gales
source_revision: 402553
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Sources of Lightning damage
uids:
- Shout_Whirlwind_Elemental_Air
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Lightning
  Details:
  - 'STR Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 4 m (13 ft) Radius'
  - 'Targets: All other creatures in the radius'
---

# Primordial Gales

**Primordial Gales** is an action unique to [Air Elementals](../../creatures/air-elemental.md). It can [Shock](../../conditions/shocked.md) all nearby creatures making them susceptible to the elemental's [Multiattack](multiattack-air-elemental.md).

## Description

Gales of cackling stormy wind swirl around you, battering at nearby creatures and [Shocking](../../conditions/shocked.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 4 m (13 ft) Radius
  - Targets: All other creatures in the radius

## Technical details

UID

`Shout_Whirlwind_Elemental_Air`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md)

## Condition: Shocked

**[Shocked](../../conditions/shocked.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot take [Reactions](../../core-rules/resources.md) and has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Dexterity](../../core-rules/abilities/dexterity.md).

## How to learn

Used by creatures: [Air Elemental](../../creatures/air-elemental.md)

## Notes

- The Air Elemental's [spell save DC](../../core-rules/dice-rolls.md) is based on Intelligence which has a modifier of -2. This gives a DC of 10 by default.
- This attack will also hit any party members or allies in range.
