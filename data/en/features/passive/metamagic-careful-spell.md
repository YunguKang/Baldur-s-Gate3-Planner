---
id: metamagic-careful-spell
title_en: 'Metamagic: Careful Spell'
section: features/passive
source_url: https://bg3.wiki/wiki/Metamagic:_Careful_Spell
source_revision: 432845
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
- Toggleable passive features
- Metamagic
uids:
- Metamagic_Careful
properties:
  Details:
  - 'Cost: Sorcery Point'
  - Toggleable
---

# Metamagic: Careful Spell

**Metamagic: Careful Spell** is a toggleable passive feature used by [Sorcerers](../../classes/sorcerer.md). This [Metamagic](../other/metamagic.md) ability allows Sorcerers to prevent harmful [Spell](../../spells/spells.md) effects affecting their allies.

## Description

Allies automatically succeed [Saving Throws](../../core-rules/saving-throws.md) against spells that required them.

## Properties

- **Details**
  - Cost: [Sorcery Point](../../core-rules/sorcery-point.md)
  - Toggleable

## Technical details

UID

`Metamagic_Careful`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 2: [Sorcerer](../../classes/sorcerer.md)

## Notes

- The sorcerer themselves also automatically succeed saving throws.
