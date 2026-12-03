---
id: death-burst-cold
title_en: Death Burst (Cold)
section: features/actions
source_url: https://bg3.wiki/wiki/Death_Burst_(Cold)
source_revision: 417596
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Cold damage
uids:
- Shout_DeathBurst_Chosen_IceMephit
- Projectile_DeathBurst_Died_IceMephit
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Cold
  Details:
  - 'DEX Save (DC 11) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Creates Area: Ice'
---

# Death Burst (Cold)

> This article is about the action to manually trigger the Ice Mephit's Death Burst. For the corresponding passive feature, see [Death Burst: Cold](../passive/death-burst-cold.md). For other variants of Death Burst, see [Death Burst](../passive/death-burst.md).

**Death Burst** is an [Ice Mephit](../../creatures/ice-mephit.md) action. The Ice Mephit explodes, dealing 4d6 [Cold](../../core-rules/damage-types/cold.md) damage to nearby creatures and freezing the ground. This explosion is also triggered if the mephit dies any other way, but it deals half damage when triggered that way.

## Description

Explode in a burst of ice that damages all nearby creatures.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 3 m (10 ft) Radius
  - Creates Area: Ice

## Technical details

UIDs

`Shout_DeathBurst_Chosen_IceMephit`

Action to trigger the explosion

`Projectile_DeathBurst_Died_IceMephit`

Explosion triggered by the action

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md)

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 3 turnsAoE: 3 m (10 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Used by creatures: [Ice Mephit](../../creatures/ice-mephit.md)

## Notes

- Manually triggering Death Burst with this action deals twice as much damage as being triggered on death with [Death Burst: Cold](../passive/death-burst-cold.md).
