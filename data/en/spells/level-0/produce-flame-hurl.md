---
id: produce-flame-hurl
title_en: 'Produce Flame: Hurl'
section: spells/level-0
source_url: https://bg3.wiki/wiki/Produce_Flame:_Hurl
source_revision: 401922
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Cantrips
- Conjuration spells
- Spells that gain benefits at higher levels
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_ProduceFlame_Hurl
properties:
  Cost: Action
  'Damage: 1~8': 1d8 Fire
  Details:
  - Attack Roll
  - 'Range: 9 m (30 ft)'
---

# Produce Flame: Hurl

**Produce Flame: Hurl** is a [cantrip (Conjuration)](../spells.md). It throws the flame you conjured in your hand by [Produce Flame](produce-flame.md) at a target.

## Description

Hurl the conjured flame in your hand at a target and let it sizzle out.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~8**: 1d8 [Fire](../../core-rules/damage-types/fire.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 9 m (30 ft)

## At higher levels

- At [character level](../../core-rules/character-level.md) 5, the damage increases to 2d8 [Fire](../../core-rules/damage-types/fire.md).
- At character level 10, the damage increases to 3d8 [Fire](../../core-rules/damage-types/fire.md).

## Technical details

UID

`Projectile_ProduceFlame_Hurl`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md), [RangeIgnoreVerticalThreshold](../technical/rangeignoreverticalthreshold-spell-flag.md), [Temporary](../technical/temporary-spell-flag.md)

## How to learn

Granted by spells:

- [Produce Flame](produce-flame.md)

## Notes

- On the turn that [Produce Flame](produce-flame.md) is cast, this ability will not cost an action to use.

## Bugs

- The version of this cantrip granted by the [Asmodeus tiefling](../../races/tiefling.md) subrace uses the character's Wisdom modifier to hurl the flame, rather than Charisma, like all other racial spells granted to tieflings.
- For clerics, the tooltip for Produce Flame does not correctly show the damage increases at levels 5 and 10. The tooltip for the throwing action, Produce Flame: Hurl, is marked correctly, and the damage scales correctly.
- Produce Flame: Hurl only remains available to a character for 99 turns, while [Produce Flame: Dismiss](produce-flame-dismiss.md) remains available until long rest. After 10 minutes of in-game time, a character is only left with the ability to dismiss the flame and cannot hurl it.
