---
id: otilukes-freezing-sphere-launch
title_en: Otiluke's Freezing Sphere (Launch)
section: spells/level-6
source_url: https://bg3.wiki/wiki/Otiluke's_Freezing_Sphere_(Launch)
source_revision: 413410
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Cold damage
- Bugs
uids:
- Projectile_FreezingSphere_Hurl
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 10~60': 10d6 Cold
  Details:
  - 'CON Save (On Save: Targets still take half damage from the explosion.)'
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Ice'
---

# Otiluke's Freezing Sphere (Launch)

**Otiluke's Freezing Sphere** is a [level 6 evocation spell](../spells.md).

## Description

Launch a ball of churning ice that explodes and damages all creatures and objects within range.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 6 Spell Slot](../spells.md)
- **Damage: 10~60**: 10d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage from the explosion.)
  - Range: 18 m (60 ft)
  - Creates Area: Ice

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_FreezingSphere_Hurl`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md), [Temporary](../technical/temporary-spell-flag.md)

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 10 turnsAoE: 6 m (20 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

This spell is a variation of:<br>[Otiluke's Freezing Sphere](otilukes-freezing-sphere.md)

## Bugs

- This variant of the spell lacks the spell flags which would prevent it from being used when [Silenced](../../conditions/silenced.md).
