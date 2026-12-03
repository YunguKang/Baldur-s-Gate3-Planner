---
id: jump-running
title_en: Jump (Running)
section: features/actions
source_url: https://bg3.wiki/wiki/Jump_(Running)
source_revision: 419989
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
uids:
- Projectile_MAG_Mobility_JumpOnDash_Action
properties:
  Details:
  - 'Range: Jump range'
  - 'Recharge: Per turn'
---

# Jump (Running)

> This article is about the special jump action granted by Fleetfingers. For the normal jump action, see [Jump](jump.md).

**Jump** is a unique variant of [Jump](jump.md) granted by the [Fleetfingers](../../equipment/handwear/fleetfingers.md) after [Dashing](dash.md) that allows the wearer to jump for free without spending [Movement Speed](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).

## Description

Jump up, down, and across. Your [Strength](../../core-rules/abilities/strength.md) affects how far you can jump.

## Properties

- **Details**
  - Range: [Jump](jump.md) range
  - Recharge: Per turn

## Technical details

UID

`Projectile_MAG_Mobility_JumpOnDash_Action`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## How to learn

Granted by items:

- [Fleetfingers](../../equipment/handwear/fleetfingers.md)

## Bugs

- Due to a conditional requirement check bug, Jump (Running) may appear to be usable on the character's hotbar (and is even selectable/targetable) on the next turn immediately following a turn in which it was used, but cannot be used until the character uses a Dash action again.
