---
id: fear-ray
title_en: Fear Ray
section: features/actions
source_url: https://bg3.wiki/wiki/Fear_Ray
source_revision: 418408
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Wisdom saving throws
- Bugs
uids:
- Target_FearRay_Spectator
- Target_UND_Spectator_Ray_Fear
properties:
  Cost: Eyestalk action
  Details:
  - WIS Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Fear Ray

> This article is about the ability used by spectator NPCs. For the version granted by The Spectator's Eye, see [Ray of Fear](../../spells/level-3/ray-of-fear.md).

**Fear Ray** is a class action available to [Spectators](../../creatures/spectator.md), that allows them to frighten a target.

## Description

Shoot an eye ray that [Frightens](../../conditions/frightened.md) its target.

## Properties

- **Cost**: [Eyestalk action](../../core-rules/eyestalk-action.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Target_FearRay_Spectator`

`Target_UND_Spectator_Ray_Fear`

Spell flags

CannotRotate, [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Used by creatures: [Spectator](../../creatures/spectator.md)

## Notes

- Spectators have two [Eyestalk actions](../../core-rules/eyestalk-action.md) per turn to use their ray attacks, though each individual ray can only be used once per turn.
- Being [Slowed](../../conditions/slowed.md) prevents using this action. While slowed, the only ray attack a spectator can use is [Wounding Ray](../../spells/level-3/wounding-ray.md).

## Bugs

- The tooltip for this ability states it applies [Frightened](../../conditions/frightened.md) for 3 turns.
