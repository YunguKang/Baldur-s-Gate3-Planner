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

**Insect Plague** is a [level 5 conjuration spell](../spells.md). It allows spellcasters to create a damaging, debilitating swarm of insects over a section of the battlefield.

## Description

Locusts attack everyone within range, make the area [Difficult Terrain](../../conditions/difficult-terrain.md), and impose [Disadvantage](../../core-rules/advantage.md) on [Perception](../../core-rules/skills/perception.md) [Checks](../../core-rules/abilities.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Damage: 4~40**: 4d10 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 18 m (60 ft)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Insect Plague
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

[Upcasting](../../core-rules/upcasting.md): Casting this spell at a higher level deals an extra 1d10 [Piercing](../../core-rules/damage-types/piercing.md) damage for each spell slot level above 5th.

## Technical details

UID

`Target_InsectPlague`

Spell flags

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Area: Insect Plague

**[Insect Plague](https://bg3.wiki/wiki/Insect_Plague_(area))**Duration: 10 turnsAoE: 6 m (20 ft) Radius Swarming, biting locusts fill the air. They deal 4d10 [Piercing](../../core-rules/damage-types/piercing.md) per turn, make the area [Difficult Terrain](../../conditions/difficult-terrain.md), and impose [Disadvantage](../../core-rules/advantage.md) on Perception [Checks](../../core-rules/abilities.md). Type: [Summoned](../../core-rules/areas.md) Condition: Insect Plague (aura) **[Insect Plague](https://bg3.wiki/wiki/Insect_Plague_(aura))** • Swarming, biting locusts fill the air. They deal 4d10 [Piercing](../../core-rules/damage-types/piercing.md) per turn, make the area [Difficult Terrain](../../conditions/difficult-terrain.md), and impose [Disadvantage](../../core-rules/advantage.md) on Perception [Checks](../../core-rules/abilities.md).

## How to learn

Classes:

- Class level 9: [Cleric](../../classes/cleric.md), [Druid](../../classes/druid.md), [Sorcerer](../../classes/sorcerer.md), [Nature Domain](../../classes/subclasses/nature-domain.md) (Domain Spell), [Tempest Domain](../../classes/subclasses/tempest-domain.md) (Domain Spell), and [Circle of the Land](../../classes/subclasses/circle-of-the-land.md) (Desert/Grassland/Swamp)

## Bugs

- Despite not dealing any [Poison](../../core-rules/damage-types/poison.md) damage, this spell is tagged as a poison `DamageType`.
- When first cast on an enemy, the combat log displays the enemy as making two separate saving throw rolls.
- After the initial cast, subsequent turns of Insect Plague use the [Constitution](../../core-rules/abilities/constitution.md) modifier of the caster, not the [spellcasting modifier](../spells.md), in order to determine [Difficulty Class](../../core-rules/dice-rolls.md).
- When upcast to [Level 6 Spell Slot](../spells.md), Insect Plague is missing a technical condition which is normally applied when a creature first enters the radius. This causes the following behavior, which is different from when cast at [Level 5 Spell Slot](../spells.md):
  - Damage is dealt both when a creature first enters the radius and when it ends it turn within the radius on the same turn.
  - Damage is dealt each time a creature exits and re-enters the radius during a turn.
