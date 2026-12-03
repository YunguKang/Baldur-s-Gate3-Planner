---
id: confusion-ray
title_en: Confusion Ray
section: features/actions
source_url: https://bg3.wiki/wiki/Confusion_Ray
source_revision: 417240
source_lastmod: '2026-11-28T13:28:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Wisdom saving throws
- Bugs
uids:
- Target_ConfusionRay_Spectator
properties:
  Cost: Eyestalk action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Confusion Ray

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Confusion Ray** is a class action available to [Spectators](../../creatures/spectator.md) that allows them to befuddle a target.

## Description

Shoot an eye ray that [Befuddles](../../conditions/befuddled-confusion-ray.md) its target.

## Properties

- **Cost**: [Eyestalk action](../../core-rules/eyestalk-action.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_ConfusionRay_Spectator`

Spell flags

CannotRotate, [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Befuddled (Confusion Ray)

**[Befuddled](../../conditions/befuddled-confusion-ray.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't control its actions and wanders around without direction.

## How to learn

Used by creatures: [Spectator](../../creatures/spectator.md)

## Notes

- This ray ability is not granted to spectators normally and can only be triggered through [Panicked Sentinel](../../conditions/panicked-sentinel.md) which is exclusive to [Honour](../../core-rules/difficulty.md) mode.
- Spectators have two [Eyestalk actions](../../core-rules/eyestalk-action.md) per turn to use their ray attacks, though each individual ray can only be used once per turn.
- Being [Slowed](../../conditions/slowed.md) prevents using this action. While slowed, the only ray attack a spectator can use is [Wounding Ray](../../spells/level-3/wounding-ray.md).

## Bugs

- The tooltip for this ability states it applies [Befuddled](../../conditions/befuddled-confusion-ray.md) for 3 turns.
