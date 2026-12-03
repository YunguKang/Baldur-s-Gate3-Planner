---
id: lunar-flare
title_en: Lunar Flare
section: spells/level-2
source_url: https://bg3.wiki/wiki/Lunar_Flare
source_revision: 437812
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 2 Spells
- Evocation spells
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Projectile_MOO_Nightsong_GuidingBolt
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 5~30': 5d6 Radiant
  Details:
  - Attack Roll
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Holy Fire'
---

# Lunar Flare

**Lunar Flare** is a [level 2 evocation spell](../spells.md). This spell is available to [Dame Aylin](../../creatures/aylin.md), and hits enemies with radiant bolt that deals [Radiant](../../core-rules/damage-types/radiant.md) damage, [Holy Fire](../../conditions/holy-fire-condition.md), and grants [Advantage](../../core-rules/advantage.md) to [Attack Roll](../../core-rules/attacks.md) made against them. It cannot be learned by party members.

## Description

Fire a mote of moonlight that spills roiling [Holy Fire](../../core-rules/surfaces/holy-fire.md) in a 2 m (7 ft) radius where it impacts.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 5~30**: 5d6 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 18 m (60 ft)
  - Creates Area: Holy Fire

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Projectile_MOO_Nightsong_GuidingBolt`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md)

## Area: Holy Fire

**[Holy Fire](../../core-rules/surfaces/holy-fire.md)**Duration: 3 turnsAoE: 2 m (7 ft) Radius Deals 1d6 [Radiant](../../core-rules/damage-types/radiant.md) damage per turn. Type: [Surface](../../core-rules/areas.md) Condition: Holy Fire **[Holy Fire](../../conditions/holy-fire-condition.md)**Duration: Whilst on surface • Takes 1~4 [Radiant](../../core-rules/damage-types/radiant.md) damage per turn.

## How to learn

Used by creatures: [Dame Aylin](../../creatures/aylin.md)

## Bugs

- The tooltip reads that this is a level one evocation spell requiring a level two spell slot.
- The tooltip incorrectly states that two turns of [Guiding Bolt](../../conditions/guiding-bolt-condition.md) are applied.
