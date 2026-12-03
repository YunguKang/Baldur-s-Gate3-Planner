---
id: crushing-flight
title_en: Crushing Flight
section: features/actions
source_url: https://bg3.wiki/wiki/Crushing_Flight
source_revision: 417418
source_lastmod: '2026-11-28T13:28:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
uids:
- Projectile_Jump_Owlbear
properties:
  Cost: Bonus Action + 6 m (20 ft) Movement Speed
  Details:
  - STR Save (Spell save DC)
  - 'Range: 21 m (70 ft)'
  - 'Recharge: Per turn'
---

# Crushing Flight

> This article is about the version of the ability used by NPC owlbears. For the version available in Wild Shape: Owlbear form, see [Crushing Flight (Owlbear Wild Shape)](crushing-flight-owlbear-wild-shape.md).

**Crushing Flight** is a class action used by [Owlbear](../../creatures/owlbear.md) creatures which lets them leap at targets and potentially knock them prone.

## Description

Leap at a target, possibly knocking it [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + 6 m (20 ft) [Movement Speed](../../core-rules/resources.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 21 m (70 ft)
  - Recharge: Per turn

## Technical details

UID

`Projectile_Jump_Owlbear`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Owlbear](../../creatures/owlbear.md) and [Shadow Plush](../../creatures/shadow-plush.md)

## Notes

- The spellcasting ability used for the DC of this ability is [Intelligence](../../core-rules/abilities/intelligence.md). With the owlbear's Intelligence of 3, this provides a modifier of -4 to the DC.
- The owlbear does not take [fall damage](https://bg3.wiki/wiki/Fall_damage) upon landing.
