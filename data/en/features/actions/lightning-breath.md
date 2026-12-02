---
id: lightning-breath
title_en: Lightning Breath
section: features/actions
source_url: https://bg3.wiki/wiki/Lightning_Breath
source_revision: 420485
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Lightning damage
- Bugs
- Breath weapons
uids:
- Zone_BreathWeapon_Lightning
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Lightning
  Details:
  - 'DEX Save (DC 8 + Constitution modifier + proficiency bonus) (On Save: Target still takes half damage.)'
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Line'
  - 'Recharge: Short rest'
---

# Lightning Breath

> This article is about the lightning breath weapon used by Blue and Bronze Dragonborn. For the attack used by Ansur, see [Lightning Breath (Ansur)](https://bg3.wiki/wiki/Lightning_Breath_(Ansur)).

**Lightning Breath** is a [dragonborn](../../races/dragonborn.md) racial [breath weapon](../../unsorted/breath-weapon.md). This action allows them to breathe a column of damaging lightning in a target direction.

## Description

Spew forth a column of lightning.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Lightning](../../core-rules/damage-types/lightning.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 8 + [Constitution](../../core-rules/abilities/constitution.md) modifier + [proficiency bonus](../../core-rules/proficiency.md)) (On Save: Target still takes half damage.)
  - Range: Self
  - AoE: 5 m (17 ft) Line
  - Recharge: [Short rest](../../core-rules/resting.md)

## At higher levels

- At [character level](../../core-rules/character-level.md) 6, the damage increases to 3d6 [Lightning](../../core-rules/damage-types/lightning.md).
- At character level 11, the damage increases to 4d6 [Lightning](../../core-rules/damage-types/lightning.md).

## Technical details

UID

`Zone_BreathWeapon_Lightning`

Spell flags

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag))

## How to learn

Races:

- Character level 1: [Blue Dragonborn](https://bg3.wiki/wiki/Blue_Dragonborn) and [Bronze Dragonborn](https://bg3.wiki/wiki/Bronze_Dragonborn)

(*Character level* is the sum of all class levels for a multi-classed character.)

## Notes

- Breath weapons use [spell save DC](../../core-rules/dice-rolls.md) calculated using [Constitution](../../core-rules/abilities/constitution.md). This means that, despite the unusual casting ability, breath weapons still benefit from [anything that improves spell save DC](../../lists/list-of-sources-that-affect-spell-save-dc.md).

## Bugs

- The in-game tooltip incorrectly describes the area of effect as a cone, when it is instead a line.
