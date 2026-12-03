---
id: blade-of-rime
title_en: Blade of Rime
section: features/actions
source_url: https://bg3.wiki/wiki/Blade_of_Rime
source_revision: 416525
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Ranged spell attacks
- Actions
- Ki actions
- Sources of Piercing damage
- Sources of Cold damage
- Spells that can be cast while silenced
uids:
- Projectile_BladeOfTheRime
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~22': 1d10 Piercing + 2d6 Cold
  Details:
  - 'Ranged Spell Attack Roll (On Miss: The shard of ice still explodes.)'
  - 'DEX Save (Spell save DC) (On Save: Damage from the explosion is negated.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Ice'
---

# Blade of Rime

**Blade of Rime** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) Monk to use their equivalent of [Ice Knife](../../spells/level-1/ice-knife.md) by expending [Ki Points](../other/ki-point.md) instead of spell slots.

## Description

Throw a shard of ice that deals 1d10 [Piercing](../../core-rules/damage-types/piercing.md) damage. It explodes and deals 2d6 [Cold](../../core-rules/damage-types/cold.md) to anyone nearby. It leaves an ice surface.

This spell can be cast while you are [Silenced](../../conditions/silenced.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + 2 [Ki Points](../other/ki-point.md)
- **Damage: 3~22**: 1d10 [Piercing](../../core-rules/damage-types/piercing.md)+ 2d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Ranged Spell [Attack Roll](../../core-rules/attacks.md) (On Miss: The shard of ice still explodes.)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Damage from the explosion is negated.)
  - Range: 18 m (60 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Ice

## Technical details

UID

`Projectile_BladeOfTheRime`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turnsAoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)
