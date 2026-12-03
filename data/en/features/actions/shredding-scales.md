---
id: shredding-scales
title_en: Shredding Scales
section: features/actions
source_url: https://bg3.wiki/wiki/Shredding_Scales
source_revision: 440466
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Honour mode
- Class actions
- Dexterity saving throws
- Sources of Slashing damage
- Reactions
- Legendary actions
uids:
- Shout_DiamondScalesBurst_Bulette
- Interrupt_DiamondScalesBurst_Bulette
properties:
  Details:
  - 'DEX Save (DC 14) (On Save: Targets still take half damage.)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Per turn'
---

# Shredding Scales

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Shredding Scales** is a legendary reaction available to the [Bulette](../../races/bulette.md) in the [Underdark](../../locations/underdark.md) in Honour mode. Once per turn, the bulette can retaliate against attackers by launching lacerating scales all around it. It loses this ability once its [Diamond Scales](../../conditions/diamond-scales.md) are destroyed by depleting the bulette's starting 100 [temporary hit points](../../core-rules/hit-points.md).

## Description

Expel crystalline scales outward, possibly causing targets to [Bleed](../../conditions/bleeding.md).

## Properties

Damage: 3~183d6 [Slashing](../../core-rules/damage-types/slashing.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Radius
  - Recharge: Per turn

## Technical details

UIDs

`Shout_DiamondScalesBurst_Bulette`

Action triggered by the reaction

`Interrupt_DiamondScalesBurst_Bulette`

Reaction which triggers the action

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## Condition: Diamond Scales

**[Diamond Scales](../../conditions/diamond-scales.md)**

- This creature has 100 [temporary hit points](../../core-rules/hit-points.md).
- While it has these temporary hit points:
  - It is grounded.
  - Any damage lower than 15 will not affect it.
  - It can use Shredding Scales immediately after being hit for the first time in a round.

## How to learn

Used by creatures: [Bulette](../../races/bulette.md)

## Notes

- The Bulette starts with [Diamond Scales](../../conditions/diamond-scales.md) active in Honour mode.
