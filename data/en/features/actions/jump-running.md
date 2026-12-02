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

> This article is about the special jump action granted by Fleetfingers. For the normal jump action, see [Jump](https://bg3.wiki/wiki/Jump).

**Jump** is a unique variant of [Jump](https://bg3.wiki/wiki/Jump) granted by the [Fleetfingers](https://bg3.wiki/wiki/Fleetfingers) after [Dashing](https://bg3.wiki/wiki/Dash) that allows the wearer to jump for free without spending [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).

## Description

Jump up, down, and across. Your [Strength](https://bg3.wiki/wiki/Strength) affects how far you can jump.

## Properties

- **Details**
  - Range: [Jump](https://bg3.wiki/wiki/Jump) range
  - Recharge: Per turn

## Technical details

UID

`Projectile_MAG_Mobility_JumpOnDash_Action`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IgnoreVisionBlock](https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)), [Invisible](https://bg3.wiki/wiki/Invisible_(spell_flag)), [IsJump](https://bg3.wiki/wiki/IsJump_(spell_flag)), [Stealth](https://bg3.wiki/wiki/Stealth_(spell_flag))

## How to learn

Granted by items:

- [Fleetfingers](https://bg3.wiki/wiki/Fleetfingers)

## Bugs

- Due to a conditional requirement check bug, Jump (Running) may appear to be usable on the character's hotbar (and is even selectable/targetable) on the next turn immediately following a turn in which it was used, but cannot be used until the character uses a Dash action again.
