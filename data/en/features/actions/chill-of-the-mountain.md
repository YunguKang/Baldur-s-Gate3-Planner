---
id: chill-of-the-mountain
title_en: Chill of the Mountain
section: features/actions
source_url: https://bg3.wiki/wiki/Chill_of_the_Mountain
source_revision: 417036
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Ranged spell attacks
- Actions
- Ki actions
- Sources of Cold damage
uids:
- Projectile_RayOfFrost_Monk
properties:
  Cost: Action + Ki Point
  'Damage: 1~10': 1d10 Cold
  Details:
  - Ranged Spell Attack Roll
  - 'Range: 18 m (60 ft)'
---

# Chill of the Mountain

**Chill of the Mountain** is an action that allows a [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md) monk to hit with cold damage and reduce the movement speed of their opponent. This action is the monk's equivalent of [Ray of Frost](../../spells/level-0/ray-of-frost.md).

## Description

Call forth the cold mountain winds and reduce the target's movement speed by 3 m (10 ft).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Ki Point](../other/ki-point.md)
- **Damage: 1~10**: 1d10 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Ranged Spell [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)

## At higher levels

At level 9 with [Improved Elemental Casting](../passive/improved-elemental-casting.md), the damage increases to 2d10 [Cold](../../core-rules/damage-types/cold.md).

## Technical details

UID

`Projectile_RayOfFrost_Monk`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## Grants:

- [Martial Arts: Bonus Unarmed Strike](../passive/martial-arts-bonus-unarmed-strike.md)

## Condition: Ray of Frost

**[Ray of Frost](../../conditions/ray-of-frost-condition.md)**

Duration: 1 turn

- [Movement Speed](../../core-rules/resources.md) is reduced by 3 m (10 ft).

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](../../classes/subclasses/way-of-the-four-elements.md)
