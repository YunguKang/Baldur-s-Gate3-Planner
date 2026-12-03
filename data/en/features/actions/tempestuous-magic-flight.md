---
id: tempestuous-magic-flight
title_en: 'Tempestuous Magic: Flight'
section: features/actions
source_url: https://bg3.wiki/wiki/Tempestuous_Magic:_Flight
source_revision: 423898
source_lastmod: '2026-11-28T13:25:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
uids:
- Projectile_Fly_TempestuousMagic
properties:
  Cost: Bonus Action
  Details: 'Range: 9 m (30 ft)'
---

# Tempestuous Magic: Flight

> This article is about the flight action available to Storm Sorcerers. For the corresponding passive feature, see [Tempestuous Magic](../passive/tempestuous-magic.md).

**Tempestuous Magic: Flight** allows a [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) Sorcerer to disengage and fly away after casting a level 1 spell or higher, without risk of being attacked by enemies.

## Description

Fly to a nearby spot without receiving [Opportunity Attacks](../passive/opportunity-attack.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**: Range: 9 m (30 ft)

## Technical details

UID

`Projectile_Fly_TempestuousMagic`

Spell flags

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), IgnoreAoO, [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [Invisible](../../spells/technical/invisible-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), NoAOEDamageOnLand, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md), [Stealth](../../spells/technical/stealth-spell-flag.md), [Temporary](../../spells/technical/temporary-spell-flag.md)

## How to learn

Classes:

- Class level 1: [Storm Sorcery](../../classes/subclasses/storm-sorcery.md)

## Notes

- Any ability classified as a levelled spell will trigger this feature, whether or not it consumes a spell slot. Examples include [ritual](https://bg3.wiki/wiki/Ritual) spells, recastable spells, scrolls, and spells from items like [Psychic Spark](../../equipment/amulets/psychic-spark.md).

## Bugs

- Tempestuous Flight cursor tooltip states it will trigger Opportunity Attacks, but this is purely a UI bug.
