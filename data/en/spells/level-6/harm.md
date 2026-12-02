---
id: harm
title_en: Harm
section: spells/level-6
source_url: https://bg3.wiki/wiki/Harm
source_revision: 446934
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 6 Spells
- Necromancy spells
- Constitution saving throws
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_Harm
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 14~84': 14d6 Necrotic
  Details:
  - 'CON Save (On Save: Target still takes half damage, but its maximum hit points are not reduced. [ See: Bugs ])'
  - 'Range: 18 m (60 ft)'
---

# Harm

**Harm** is a [level 6 necromancy spell](https://bg3.wiki/wiki/Spells). It allows spellcasters to greatly enfeeble an enemy.

## Description

Reduce a target's maximum [hit points](https://bg3.wiki/wiki/Hit_points), but never below 1.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 6 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 14~84**: 14d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Target still takes half damage, but its maximum hit points are not reduced.*[See: Bugs]*)
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Harm`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Harm

**[Harm](https://bg3.wiki/wiki/Harm_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity's maximum [hit points](https://bg3.wiki/wiki/Hit_points) have been reduced by the damage inflicted by the Harm spell.

## How to learn

Classes:

- Class level 11: [Cleric](https://bg3.wiki/wiki/Cleric)

## Bugs

- On a failed saving throw, Harm reduces the target's maximum hit points by 14d6 but does not actually inflict any [Necrotic](https://bg3.wiki/wiki/Necrotic) damage. This means that it does not trigger damage riders or other effects which require a damage source. Furthermore, the effective damage dealt (through the reduction in maximum hit points) is reduced by the amount of hit points the target was already missing, potentially to zero. A target's maximum hit points cannot be reduced below 1. If a target with a hit point maximum of only 1 fails their save, the spell has no effect.
  - On a successful saving throw, Harm deals 14d6 / 2 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage as expected. If this damage would reduce a target below 1 hit point, they are instead [Knocked Out](https://bg3.wiki/wiki/Knocked_Out_(Temporary)) at 1 hit point, potentially ending combat.
- Creatures immune to [disease](https://bg3.wiki/wiki/Disease) receive no damage if they fail their save, but still take half damage if they succeed.
