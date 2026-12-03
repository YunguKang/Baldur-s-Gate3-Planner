---
id: luminous-arrow
title_en: Luminous Arrow
section: spells/level-1
source_url: https://bg3.wiki/wiki/Luminous_Arrow
source_revision: 448337
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Bonus actions
- Sources of Radiant damage
- Patch 8 content
uids:
- Projectile_StarryForm_Archer_Damage
properties:
  Cost: Bonus Action
  'Damage: 1~8 + modifiers': 1d8 + Spellcasting modifier Radiant
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Per turn'
---

# Luminous Arrow

**Luminous Arrow** is a [level 1 evocation spell](../spells.md). It allows a [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md) druid using [Starry Form: Archer](../../features/actions/starry-form-archer.md) to deal radiant damage to a target at a distance.

## Description

Shoot a luminous arrow at a target.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~8 + modifiers**: 1d8 + [Spellcasting modifier](../spells.md) [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Recharge: Per turn

## At higher levels

At Level 10, [Twinkling Constellations](../../features/passive/twinkling-constellations.md) increases the base damage to 2d8 [Radiant](../../core-rules/damage-types/radiant.md).

## Technical details

UID

`Projectile_StarryForm_Archer_Damage`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md), [Temporary](../technical/temporary-spell-flag.md)

## How to learn

Classes:

- Class level 2: [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md)

## Notes

- When receiving this ability via Starry Form, this spell is not granted with [Wisdom](../../core-rules/abilities/wisdom.md) as its [spellcasting modifier](../spells.md), and instead uses the spellcasting modifier of the most recently acquired spellcasting class.
- Due to data inheritance from [Guiding Bolt](guiding-bolt.md), Luminous Arrow is flagged as a level 1 [Evocation](../../lists/evocation.md) [Spell](../spells.md). This can lead to interactions with features such as [Tempestuous Magic](../../features/passive/tempestuous-magic.md) and [Empowered Evocation](../../features/passive/empowered-evocation.md), and leaves Luminous Arrow subject to being [Counterspelled](../level-3/counterspell.md).
- The damage dealt by this attack is [non-magical](../../core-rules/resistances.md), while the damage dealt by [Dazzling Breath](../../features/actions/dazzling-breath.md) is magical.
