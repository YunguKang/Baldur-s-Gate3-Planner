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

> This article is about the version of the action used by spectator NPCs. For the version available through the Burnished Ring, see [Paralyzing Ray](../../spells/level-3/paralyzing-ray.md).

**Paralysing Ray** is a class action available to [Spectators](../../creatures/spectator.md), that allows them to [Paralyse](../../conditions/paralysed.md) a target.

## Description

Shoot an eye ray that [Paralyses](../../conditions/paralysed.md) its target.

## Properties

- **Cost**: [Eyestalk action](../../core-rules/eyestalk-action.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## Technical details

UIDs

`Target_ParalyzingRay_Spectator`

`Target_UND_Spectator_Ray_Paralyzing`

Spell flags

CannotRotate, [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Spectator](../../creatures/spectator.md)

## Bugs

- The tooltip for this ability states it applies [Paralysed](../../conditions/paralysed.md) for 3 turns.
