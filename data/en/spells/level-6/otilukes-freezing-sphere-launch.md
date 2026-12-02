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

**Otiluke's Freezing Sphere** is a [level 6 evocation spell](https://bg3.wiki/wiki/Spells).

## Description

Launch a ball of churning ice that explodes and damages all creatures and objects within range.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 10~60**: 10d6 [Cold](https://bg3.wiki/wiki/Cold)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage from the explosion.)
  - Range: 18 m (60 ft)
  - Creates Area: Ice

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_FreezingSphere_Hurl`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## Area: Ice

**[Ice](https://bg3.wiki/wiki/Ice)**Duration: 10 turnsAoE: 6 m (20 ft) Radius Difficult terrain - [movement speed](https://bg3.wiki/wiki/Movement_speed) is halved and creatures may fall Prone. Type: [Surface](https://bg3.wiki/wiki/Area#Surface) Condition: Prone **[Prone](https://bg3.wiki/wiki/Prone)**Duration: 1 turn[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) • Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).<br>• Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.<br>• Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain)**Duration: Whilst on surface • [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) halved

## How to learn

This spell is a variation of:<br>[Otiluke's Freezing Sphere](https://bg3.wiki/wiki/Otiluke%27s_Freezing_Sphere)

## Bugs

- This variant of the spell lacks the spell flags which would prevent it from being used when [Silenced](https://bg3.wiki/wiki/Silenced).
