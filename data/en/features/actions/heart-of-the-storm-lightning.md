---
id: heart-of-the-storm-lightning
title_en: 'Heart of the Storm: Lightning'
section: features/actions
source_url: https://bg3.wiki/wiki/Heart_of_the_Storm:_Lightning
source_revision: 419409
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Sources of Lightning damage
uids:
- Projectile_HeartOfTheStorm_Lightning
properties:
  Details:
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All enemies in the radius'
---

# Heart of the Storm: Lightning

**Heart of the Storm: Lightning** is a [Storm Sorcery](../../classes/subclasses/storm-sorcery.md) [Sorcerer](../../classes/sorcerer.md) free reaction, part of [Heart of the Storm](../passive/heart-of-the-storm.md), that creates a storm that deals half your Sorcerer level, rounded down, when you cast a lightning spell.

## Description

When you cast a [spell](../../spells/spells.md) that deals [Lightning](../../core-rules/damage-types/lightning.md) damage, you cause a small, local storm. All enemies within 6 m (20 ft) take (Sorcerer level / 2) [Lightning](../../core-rules/damage-types/lightning.md) damage.

## Properties

DamageSorcerer level / 2 [Lightning](../../core-rules/damage-types/lightning.md)

- **Details**
  - Range: Self
  - AoE: 6 m (20 ft) Radius
  - Targets: All enemies in the radius

## Technical details

UID

`Projectile_HeartOfTheStorm_Lightning`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## How to learn

Granted by features:

- [Heart of the Storm](../passive/heart-of-the-storm.md)

## Notes

- The following spells can trigger this reaction:
  - [Call Lightning](../../spells/level-3/call-lightning.md) / [Activate Call Lightning](../../spells/level-3/activate-call-lightning.md)
  - [Chain Lightning](../../spells/level-6/chain-lightning.md)
  - [Chromatic Orb: Lightning](../../spells/level-1/chromatic-orb-lightning.md)
  - [Glyph of Warding: Lightning](../../spells/level-3/glyph-of-warding-lightning.md)
  - [Lightning Arrow](../../spells/level-3/lightning-arrow.md)
  - [Lightning Bolt](../../spells/level-3/lightning-bolt.md)
  - [Shocking Grasp](../../spells/level-0/shocking-grasp.md) including through [War Caster: Opportunity Spell](../passive/war-caster-opportunity-spell.md)
  - [Witch Bolt](../../spells/level-1/witch-bolt.md) / [Activate Witch Bolt](../../spells/level-0/activate-witch-bolt.md)
- Additionally, the following non-damaging spells can also trigger this reaction:
  - [Bolts of Doom](../../spells/level-4/bolts-of-doom.md)
  - [Conjure Elemental: Air Elemental](../../spells/level-5/conjure-elemental-air-elemental.md)
  - [Conjure Elemental: Air Myrmidon](../../spells/level-6/conjure-elemental-air-myrmidon.md)
  - [Planar Ally: Djinni](../../spells/level-6/planar-ally-djinni.md)
- Any other spell will not trigger this reaction, including spells which deal [Lightning](../../core-rules/damage-types/lightning.md) damage through effects like [Lightning Charges](../../conditions/lightning-charges.md).
