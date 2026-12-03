---
id: throw-ogre-brute
title_en: Throw (Ogre Brute)
section: features/actions
source_url: https://bg3.wiki/wiki/Throw_(Ogre_Brute)
source_revision: 424204
source_lastmod: '2026-11-28T13:29:06Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Bludgeoning damage
uids:
- Throw_GOB_Ogre_Throw
properties:
  Cost: Action
  'Damage: 1~4': 1d4 Bludgeoning
  Details:
  - Attack Roll
  - 'Range: 29 m (97 ft)'
  - 'AoE: 2 m (7 ft) Radius'
---

# Throw (Ogre Brute)

> Not to be confused with [Throw](throw.md)

**Throw** is a class action used by an [Ogre Brute](../../creatures/ogre-brute.md) which allows the user to throw barrels at enemies.

## Description

Throw a character or item from the world or your inventory.

Your [Strength](../../core-rules/abilities/strength.md) affects how much weight you can throw. Heavier items deal more damage.

The damage of weapons with the [thrown](../../equipment/weapon-properties/thrown.md) property is the same as the weapon's melee damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~4**: 1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Range: 29 m (97 ft)
  - AoE: 2 m (7 ft) Radius

## Technical details

UID

`Throw_GOB_Ogre_Throw`

Spell flags

[HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), InventorySelection, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## How to learn

Used by creatures: [Ogre Brute](../../creatures/ogre-brute.md)

## Notes

- Only usable if there is a nearby [barrel](../../items/other/wooden-barrel.md) to throw.
