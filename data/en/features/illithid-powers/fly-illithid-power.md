---
id: fly-illithid-power
title_en: Fly (Illithid Power)
section: features/illithid-powers
source_url: https://bg3.wiki/wiki/Fly_(Illithid_Power)
source_revision: 418638
source_lastmod: '2026-11-28T13:24:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Movement-expending actions
- Bugs
- Illithid Powers
uids:
- Projectile_TAD_Levitate
properties:
  Cost: Movement Speed (Half cost)
  Details: 'Range: 18 m (60 ft)'
---

# Fly (Illithid Power)

> This article is about the partial-illithid power. For the upgraded full-illithid version, see [Levitate](https://bg3.wiki/wiki/Levitate). For other uses, see [Fly (disambiguation)](https://bg3.wiki/wiki/Fly_(disambiguation)).

**Fly** is a movement action and [illithid power](illithid-powers.md) which allows a character to fly to a target position using [movement speed](../../core-rules/resources.md) at half cost. It is unlocked automatically for characters who become [partial-illithids](../../races/partial-illithid.md). This action is functionally equivalent to the normal [Fly](../actions/fly-class-action.md) action and differs only visually.

## Description

Fly to a target position.

## Properties

- **Cost**: [Movement Speed (Half cost)](../../core-rules/resources.md)
- **Details**: Range: 18 m (60 ft)

## Technical details

UID

`Projectile_TAD_Levitate`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md)

## How to learn

Used by creatures: [Partial-illithid](../../races/partial-illithid.md)

## Bugs

- While it is supposed to replace the Jump action's keybinding, this interaction is unreliable and seems to be bugged. It will often initially work, but then be reset to Jump when e.g. loading a saved game.
