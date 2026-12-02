---
id: paralysing-ray
title_en: Paralysing Ray
section: features/actions
source_url: https://bg3.wiki/wiki/Paralysing_Ray
source_revision: 437990
source_lastmod: '2026-11-28T13:25:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Bugs
uids:
- Target_ParalyzingRay_Spectator
- Target_UND_Spectator_Ray_Paralyzing
properties:
  Cost: Eyestalk action
  Details:
  - CON Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Paralysing Ray

> This article is about the version of the action used by spectator NPCs. For the version available through the Burnished Ring, see [Paralyzing Ray](https://bg3.wiki/wiki/Paralyzing_Ray).

**Paralysing Ray** is a class action available to [Spectators](https://bg3.wiki/wiki/Spectator), that allows them to [Paralyse](https://bg3.wiki/wiki/Paralysed_(condition)) a target.

## Description

Shoot an eye ray that [Paralyses](https://bg3.wiki/wiki/Paralysed) its target.

## Properties

- **Cost**: [Eyestalk action](https://bg3.wiki/wiki/Eyestalk_Action)
- **Details**
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Range: 18 m (60 ft)

## Technical details

UIDs

`Target_ParalyzingRay_Spectator`

`Target_UND_Spectator_Ray_Paralyzing`

Spell flags

CannotRotate, [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## Condition: Paralysed

**[Paralysed](https://bg3.wiki/wiki/Paralysed)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Attacks against the entity are always [critical hits](https://bg3.wiki/wiki/Critical_hit) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](https://bg3.wiki/wiki/Advantage).
- Affected entity automatically fails all [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Used by creatures: [Spectator](https://bg3.wiki/wiki/Spectator)

## Bugs

- The tooltip for this ability states it applies [Paralysed](https://bg3.wiki/wiki/Paralysed) for 3 turns.
