---
id: drunken-inhale
title_en: Drunken Inhale
section: spells/level-1
source_url: https://bg3.wiki/wiki/Drunken_Inhale
source_revision: 448339
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Poison damage
- Bugs
- Actions that push or pull
uids:
- Zone_Inhale_Djinni
properties:
  Cost: Action
  'Damage: 4~32': 4d8 Poison
  Details:
  - 'CON Save (Spell save DC) (On Save: Target still takes one quarter damage, but are not pulled closer or made Drunk.)'
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Cone'
  - 'Pulls: 8 m (27 ft)'
---

# Drunken Inhale

**Drunken Inhale** is a [level 1 evocation spell](https://bg3.wiki/wiki/Spells). This spell allows spellcasters to damage and intoxicate creatures in an area in front of them. It cannot be learned by party members.

## Description

Compel foes toward you with an intoxicating wind that makes them [Drunk](https://bg3.wiki/wiki/Drunk).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 4~32**: 4d8 [Poison](https://bg3.wiki/wiki/Poison)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC)) (On Save: Target still takes one quarter damage, but are not pulled closer or made Drunk.)
  - Range: Self
  - AoE: 5 m (17 ft) Cone
  - Pulls: 8 m (27 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_Inhale_Djinni`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## Condition: Drunk

**[Drunk](https://bg3.wiki/wiki/Drunk)**

Duration: 1 turn

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Dexterity](https://bg3.wiki/wiki/Dexterity) and [Charisma](https://bg3.wiki/wiki/Charisma) [Checks](https://bg3.wiki/wiki/Ability_Check).

## How to learn

Used by creatures: [Planar Ally: Djinni](https://bg3.wiki/wiki/Planar_Ally:_Djinni)

## Bugs

- Due to a coding error, targets are not pulled closer to the Djinni on a failed saving throw.
- The tooltip says that targets still take half damage on a successful save, but they actually take (2d8)/2 [Poison](https://bg3.wiki/wiki/Poison) damage which is a quarter of the normal damage.
