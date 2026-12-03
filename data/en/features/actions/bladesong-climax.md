---
id: bladesong-climax
title_en: Bladesong Climax
section: features/actions
source_url: https://bg3.wiki/wiki/Bladesong_Climax
source_revision: 335622
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Bonus actions
- Movement-expending actions
- Sources of Force damage
- Patch 8 content
uids:
- Projectile_Bladesong_Finisher
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  'Damage: 2~12': 1d6 Force + 1d6 Force (Per Bladesong Damage Charge)
  'Healing: 2~12': 1d6 Healing + 1d6 Healing (Per Bladesong Healing Charge)
  Details:
  - 'INT Save (Spell save DC) (On Save: Enemies still take half damage.)'
  - 'Range: 9 m (30 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# Bladesong Climax

**Bladesong Climax** is the finale of a [Bladesinging](../../classes/subclasses/bladesinging.md) wizard's [Bladesong](bladesong.md). The Bladesinger leaps to a target position and unleashes the charges accumulated over the course of the Bladesong to heal allies and damage enemies.

## Description

Unleash the full damaging and healing effects of your Bladesong at once. Your [Bladesong Damage Charges](../../conditions/bladesong-damage-charge.md) will harm enemies an additional 1d6 [Force](../../core-rules/damage-types/force.md) damage, and your [Bladesong Healing Charges](../../conditions/bladesong-healing-charge.md) will heal you and your allies an additional 1d6 [Hit Points](../../core-rules/hit-points.md).

This will end your [Bladesong](../../conditions/bladesinging-condition.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 3 m (10 ft) [Movement Speed](../../core-rules/resources.md)
- **Damage: 2~12**: 1d6 [Force](../../core-rules/damage-types/force.md)+ 1d6 [Force](../../core-rules/damage-types/force.md) (Per Bladesong Damage Charge)
- **Healing: 2~12**: 1d6 [Healing](../../core-rules/healing.md)+ 1d6 [Healing](../../core-rules/healing.md) (Per Bladesong Healing Charge)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Enemies still take half damage.)
  - Range: 9 m (30 ft)
  - AoE: 3 m (10 ft) Radius

## Technical details

UID

`Projectile_Bladesong_Finisher`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## How to learn

Granted by spells:

- [Bladesong](bladesong.md)

## Notes

- Bladesong Climax is a [Jump](jump.md) action with a base range of 9 m (30 ft) instead of 4.5 m (15 ft). Everything that increases the range of normal jumps, particularly [Enhance Leap](../../spells/level-1/enhance-leap.md), will also increase the range of Bladesong Climax.
