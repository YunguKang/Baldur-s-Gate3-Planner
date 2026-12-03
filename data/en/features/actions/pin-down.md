---
id: pin-down
title_en: Pin Down
section: features/actions
source_url: https://bg3.wiki/wiki/Pin_Down
source_revision: 421818
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Ranged weapon attacks
- Actions
uids:
- Projectile_PinDown
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
---

# Pin Down

> See also: [Hamstring Shot](hamstring-shot.md)

**Pin Down** is an NPC-exclusive [weapon action](https://bg3.wiki/wiki/Weapon_action) which hinders a target's movement speed with a ranged attack.

## Description

Deal regular damage and reduce target's [Movement Speed](../../core-rules/resources.md) by 3 m (10 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Projectile_PinDown`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Condition: Pinned Down

**[Pinned Down](../../conditions/pinned-down-condition.md)**

Duration: 2 turns

- [Movement Speed](../../core-rules/resources.md) is reduced by 3 m (10 ft).

## How to learn

Used by creatures: [Dalthar](../../creatures/dalthar.md), [Murmath](../../creatures/murmath.md), and [Pinta](../../creatures/pinta.md)

## Notes

- In [Early Access](../../meta/early-access.md), longbows and shortbows granted Pin Down, but this was replaced by [Hamstring Shot](hamstring-shot.md) in the release version. It remains in the game as an NPC-exclusive weapon action assigned to a handful of Act One NPCs.
