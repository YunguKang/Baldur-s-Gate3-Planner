---
id: metamagic-subtle-spell
title_en: 'Metamagic: Subtle Spell'
section: features/passive
source_url: https://bg3.wiki/wiki/Metamagic:_Subtle_Spell
source_revision: 432851
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
- Toggleable passive features
- Metamagic
uids:
- Metamagic_Subtle
properties:
  Details:
  - 'Cost: Sorcery Point'
  - Toggleable
---

# Metamagic: Subtle Spell

**Metamagic: Subtle Spell** is a toggleable passive feature used by [Sorcerers](../../classes/sorcerer.md). This [Metamagic](../other/metamagic.md) ability allows Sorcerers to cast [Spells](../../spells/spells.md) without chanting or hand movements and allows them to ignore the [Silenced](../../conditions/silenced.md) condition. However, spells cast with Subtle Spell can still be countered by enemy casters using Counterspell.

## Description

You can cast spells while [Silenced](../../conditions/silenced.md).

## Properties

- **Details**
  - Cost: [Sorcery Point](../../core-rules/sorcery-point.md)
  - Toggleable

## Technical details

UID

`Metamagic_Subtle`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 3: [Sorcerer](../../classes/sorcerer.md)

Used by creatures:

- [Metamage Persecutor](https://bg3.wiki/wiki/Metamage_Persecutor)

## Notes

- Casting any cantrip or spell with Metamagic: Subtle Spell while sneaking will not break concealment, you will roll a stealth roll as if you were under the effects of [Greater Invisibility](../../spells/level-4/greater-invisibility.md).
