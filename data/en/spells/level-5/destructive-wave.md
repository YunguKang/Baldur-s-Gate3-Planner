---
id: destructive-wave
title_en: Destructive Wave
section: spells/level-5
source_url: https://bg3.wiki/wiki/Destructive_Wave
source_revision: 365059
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Thunder damage
- Sources of Radiant damage
- Bugs
- Sources of Necrotic damage
uids:
- Shout_DestructiveWave
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 10~60': 5d6 Thunder + 5d6 Radiant
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 9 m (30 ft)'
  - 'Targets: Enemies only'
---

# Destructive Wave

**Destructive Wave** is a [level 5 evocation spell](https://bg3.wiki/wiki/Spells). It allows the caster to create a massive shockwave that damages enemies and can possibly knock them prone.

## Description

Create a shockwave of either divine or malevolent thunder that damages nearby enemies and possibly knocks them [Prone](https://bg3.wiki/wiki/Prone).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Level 5 Spell Slot](https://bg3.wiki/wiki/Spells#Spell_slots)
- **Damage: 10~60**: 5d6 [Thunder](https://bg3.wiki/wiki/Thunder)+ 5d6 [Radiant](https://bg3.wiki/wiki/Radiant)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) (On Save: Targets still take half damage.)
  - Range: 9 m (30 ft)
  - Targets: Enemies only

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_DestructiveWave`

Spell flags

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Variants

- [Destructive Wave: Necrotic](https://bg3.wiki/wiki/Destructive_Wave:_Necrotic)
- [Destructive Wave: Radiant](https://bg3.wiki/wiki/Destructive_Wave:_Radiant)

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Classes:

- Class level 9: [Tempest Domain](https://bg3.wiki/wiki/Tempest_Domain) (Domain Spell) and [Light Domain](https://bg3.wiki/wiki/Light_Domain) (Domain Spell)

Other ways to learn:

- Granted by [Markoheshkir](https://bg3.wiki/wiki/Markoheshkir) with [Bone-shaking Thunder](https://bg3.wiki/wiki/Bone-shaking_Thunder) active (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest))

## Notes

- This spell only affects enemies, so it can be used without risk of friendly fire.
- This spell can only be learned by [Tempest clerics](https://bg3.wiki/wiki/Tempest_cleric) and [Light clerics](https://bg3.wiki/wiki/Light_cleric) despite being a [paladin spell](https://bg3.wiki/wiki/Paladin_spells) in D&D 5e, as [paladins](https://bg3.wiki/wiki/Paladin) do not get access to level 5 spells until level 17 in D&D 5e.

## Bugs

- This spell is classified as a [Radiant](https://bg3.wiki/wiki/Radiant) or [Necrotic](https://bg3.wiki/wiki/Necrotic) spell depending on the variant rather than a [Thunder](https://bg3.wiki/wiki/Thunder) spell. This means it will not work with Tempest Domain's [Destructive Wrath](https://bg3.wiki/wiki/Destructive_Wrath) or [Bone-shaking Thunder's](https://bg3.wiki/wiki/Bone-shaking_Thunder) bonus damage.
