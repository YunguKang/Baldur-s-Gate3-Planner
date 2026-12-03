---
id: arrow-of-ice-trap
title_en: Arrow of Ice (trap)
section: features/actions
source_url: https://bg3.wiki/wiki/Arrow_of_Ice_(trap)
source_revision: 429287
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Sources of Cold damage
uids:
- Projectile_ArrowOfIce_Trap
properties:
  Details:
  - 'DEX Save (DC 12) (On Save: Targets take half damage)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Ice'
---

# Arrow of Ice (trap)

**Arrow of Ice** is a trap action used to inflict [Cold](../../core-rules/damage-types/cold.md) damage on unsuspecting enemies.

## Properties

Damage: 2~82d4 [Cold](../../core-rules/damage-types/cold.md)

- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12) (On Save: Targets take half damage)
  - Range: 18 m (60 ft)
  - Creates Area: Ice

## Technical details

UID

`Projectile_ArrowOfIce_Trap`

Spell flags

DisplayInItemTooltip, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), ImmediateCast, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsTrap](../../spells/technical/istrap-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**AoE: 2 m (7 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Other ways to learn:

- Triggered by the [Gargoyle Head](../../world/gargoyle-head.md) in the [Sorcerous Vault](../../locations/sorcerous-vault.md).
