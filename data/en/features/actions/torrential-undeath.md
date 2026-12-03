---
id: torrential-undeath
title_en: Torrential Undeath
section: features/actions
source_url: https://bg3.wiki/wiki/Torrential_Undeath
source_revision: 426951
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Class actions
- Reactions
- Legendary actions
uids:
- Zone_LOW_FatherCarrion_SpiritParade
properties:
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Cube'
  - 'Recharge: Per turn'
---

# Torrential Undeath

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Torrential Undeath** is a legendary action available to [Mystic Carrion](../../creatures/mystic-carrion.md) in Honour mode.

## Description

Unleash a barrage of spiritual energy, granting undead [Guardian Wraiths](../../conditions/guardian-wraiths.md) while haunting other creatures with [Wrathful Spirits](../../conditions/wrathful-spirits.md).

## Properties

- **Details**
  - Range: 18 m (60 ft)
  - AoE: 3 m (10 ft) Cube
  - Recharge: Per turn

## Technical details

UID

`Zone_LOW_FatherCarrion_SpiritParade`

Action triggered by reaction

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Guardian Wraiths

**[Guardian Wraiths](../../conditions/guardian-wraiths.md)**

Duration: 1 turn

- Affected entity is [Immune](../../core-rules/resistances.md) to all damage. When this effect ends, the entity will be healed for 6d8 [Hit Points](../../core-rules/hit-points.md), unless it is ended by [Greater Restoration](../../spells/level-5/greater-restoration.md) or [Remove Curse](../../spells/level-3/remove-curse.md).

## Condition: Wrathful Spirits

**[Wrathful Spirits](../../conditions/wrathful-spirits.md)**

Duration: 1 turn

- Spiritual energy has [Frightened](../../conditions/frightened.md) this creature and is making it [Vulnerable](../../core-rules/resistances.md) to all damage.

## How to learn

Used by creatures: [Mystic Carrion](../../creatures/mystic-carrion.md)

## Notes

- Starting in [Patch #7](../../meta/patch-notes.md), this action also applies Guardian Wraiths condition to Mystic Carrion as well.
