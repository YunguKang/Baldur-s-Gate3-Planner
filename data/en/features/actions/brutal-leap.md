---
id: brutal-leap
title_en: Brutal Leap
section: features/actions
source_url: https://bg3.wiki/wiki/Brutal_Leap
source_revision: 433648
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
uids:
- Projectile_MAG_Barbarian_BrutalLeap
- Projectile_Jump_Minotaur
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  Details:
  - STR Save (Spell save DC)
  - 'Range: 9 m (30 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Per turn'
---

# Brutal Leap

**Brutal Leap** is a class action available to [Minotaurs](../../creatures/minotaur.md) that allows them to leap and damage foes.

## Description

Leap at a target and possibly knock it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 3 m (10 ft) [Movement Speed](../../core-rules/resources.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 9 m (30 ft)
  - AoE: 3 m (10 ft) Radius
  - Recharge: Per turn

## Technical details

UIDs

`Projectile_MAG_Barbarian_BrutalLeap`

Version available to players through Bonespike Boots

`Projectile_Jump_Minotaur`

NPC-only version

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by items:

- [Bonespike Boots](../../equipment/footwear/bonespike-boots.md)

Used by creatures: [Minotaur](../../creatures/minotaur.md)

## Notes

- The prone effect is applied to every enemy in a 3 m (10 ft) radius.
- The base range is 9 m (30 ft) and does not scale with Strength like a normal [Jump](jump.md). Other bonuses to jump range like [Enhance Leap](../../spells/level-1/enhance-leap.md) and [Athlete](../../feats/feats.md) *do* increase Brutal Leap's range. In particular, the [Refined Vaulting](../passive/refined-vaulting.md) passive also granted by the Bonespike Boots increases the range to 10.5 m (35 ft). The ingame tooltip does not use decimals so it will state 11 metres instead of the actual 10.5 that the wearer receives.
- Rage is persisted by using this ability, whether targets fail the save or not.
- Sanctuary is maintained while using this ability, whether targets fail the save or not.
