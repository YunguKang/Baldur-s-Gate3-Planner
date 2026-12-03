---
id: heart-of-the-storm-thunder
title_en: 'Heart of the Storm: Thunder'
section: features/actions
source_url: https://bg3.wiki/wiki/Heart_of_the_Storm:_Thunder
source_revision: 444612
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Sources of Thunder damage
uids:
- Projectile_HeartOfTheStorm_Thunder
properties:
  Details:
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All enemies in the radius'
---

# Heart of the Storm: Thunder

**Heart of the Storm: Thunder** is a [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) [Sorcerer](../../classes/sorcerer.md) class action, part of [Heart of the Storm](../passive/heart-of-the-storm.md), that creates a storm that deals half your Sorcerer level, rounded down, when you cast a thunder spell.

## Description

When you cast a [spell](../../spells/spells.md) of level 1 or higher that deals [Thunder](../../core-rules/damage-types/thunder.md) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Thunder](../../core-rules/damage-types/thunder.md) damage.

## Properties

DamageSorcerer level / 2 [Thunder](../../core-rules/damage-types/thunder.md)

- **Details**
  - Range: Self
  - AoE: 6 m (20 ft) Radius
  - Targets: All enemies in the radius

## Technical details

UID

`Projectile_HeartOfTheStorm_Thunder`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Granted by features:

- [Heart of the Storm](../passive/heart-of-the-storm.md)

## Notes

- The following spells can trigger this reaction:
  - [Chromatic Orb: Thunder](../../spells/level-1/chromatic-orb-thunder.md)
  - [Glyph of Warding: Thunder](../../spells/level-3/glyph-of-warding-thunder.md)
  - [Shatter](../../spells/level-2/shatter.md)
  - [Thunderous Smite](../../spells/level-1/thunderous-smite.md)
  - [Thunderwave](../../spells/level-1/thunderwave.md)
- The following non-damaging spells can also trigger this reaction:
  - [Bone-shaking Thunder](../../spells/level-4/bone-shaking-thunder.md)
  - [Conjure Elemental: Earth Elemental](../../spells/level-5/conjure-elemental-earth-elemental.md)
  - [Conjure Elemental: Earth Myrmidon](../../spells/level-6/conjure-elemental-earth-myrmidon.md)
  - [Conjure Minor Elemental: Mud Mephits](../../spells/level-4/conjure-minor-elemental-mud-mephits.md)
- No other spell triggers this reaction. This includes spells that normally deal Thunder damage, like [Destructive Wave](../../spells/level-5/destructive-wave.md), as well as any other spell which deals [Thunder](../../core-rules/damage-types/thunder.md) damage through effects like [Phalar Aluve: Shriek](phalar-aluve-shriek.md).
