---
id: insect-plague
title_en: Insect Plague
section: spells/level-5
source_url: https://bg3.wiki/wiki/Insect_Plague
source_revision: 429848
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Constitution saving throws
- Actions
- Sources of Piercing damage
- Bugs
uids:
- Target_InsectPlague
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 4~40': 4d10 Piercing
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Insect Plague'
  - Concentration
---

# Insect Plague

> This article is about the spell. For other uses, see [Insect Plague (disambiguation)](https://bg3.wiki/wiki/Insect_Plague_(disambiguation)).

**Insect Plague** is a [level 5 conjuration spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to create a damaging, debilitating swarm of insects over a section of the battlefield.

## Description

Locusts attack everyone within range, make the area [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain), and impose [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Perception](https://bg3.wiki/wiki/Perception) [Checks](https://bg3.wiki/wiki/Ability_Check).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 4~40**: 4d10 [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Insect Plague
  - [Concentration](https://bg3.wiki/wiki/Concentration)

## At higher levels

[Upcasting](https://bg3.wiki/wiki/Upcasting): Casting this spell at a higher level deals an extra 1d10 [Piercing](https://bg3.wiki/wiki/Piercing) damage for each spell slot level above 5th.

## Technical details

UID

`Target_InsectPlague`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Insect Plague

**[Insect Plague](https://bg3.wiki/wiki/Insect_Plague_(area))**Duration: 10 turnsAoE: 6 m (20 ft) Radius Swarming, biting locusts fill the air. They deal 4d10 [Piercing](https://bg3.wiki/wiki/Piercing) per turn, make the area [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain), and impose [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Perception [Checks](https://bg3.wiki/wiki/Checks). Type: [Summoned](https://bg3.wiki/wiki/Area#Summoned) Condition: Insect Plague (aura) **[Insect Plague](https://bg3.wiki/wiki/Insect_Plague_(aura))** • Swarming, biting locusts fill the air. They deal 4d10 [Piercing](https://bg3.wiki/wiki/Piercing) per turn, make the area [Difficult Terrain](https://bg3.wiki/wiki/Difficult_Terrain), and impose [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Perception [Checks](https://bg3.wiki/wiki/Ability_Check).

## How to learn

Classes:

- Class level 9: [Cleric](https://bg3.wiki/wiki/Cleric), [Druid](https://bg3.wiki/wiki/Druid), [Sorcerer](https://bg3.wiki/wiki/Sorcerer), [Nature Domain](https://bg3.wiki/wiki/Nature_Domain) (Domain Spell), [Tempest Domain](https://bg3.wiki/wiki/Tempest_Domain) (Domain Spell), and [Circle of the Land](https://bg3.wiki/wiki/Circle_of_the_Land) (Desert/Grassland/Swamp)

## Bugs

- Despite not dealing any [Poison](https://bg3.wiki/wiki/Poison) damage, this spell is tagged as a poison `DamageType`.
- When first cast on an enemy, the combat log displays the enemy as making two separate saving throw rolls.
- After the initial cast, subsequent turns of Insect Plague use the [Constitution](https://bg3.wiki/wiki/Constitution) modifier of the caster, not the [spellcasting modifier](https://bg3.wiki/wiki/Spells#Spell_saves), in order to determine [Difficulty Class](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC).
- When upcast to [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots), Insect Plague is missing a technical condition which is normally applied when a creature first enters the radius. This causes the following behavior, which is different from when cast at [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots):
  - Damage is dealt both when a creature first enters the radius and when it ends it turn within the radius on the same turn.
  - Damage is dealt each time a creature exits and re-enters the radius during a turn.
