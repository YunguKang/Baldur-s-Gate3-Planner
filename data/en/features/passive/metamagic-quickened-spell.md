---
id: metamagic-quickened-spell
title_en: 'Metamagic: Quickened Spell'
section: features/passive
source_url: https://bg3.wiki/wiki/Metamagic:_Quickened_Spell
source_revision: 432850
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
- Toggleable passive features
- Metamagic
uids:
- Metamagic_Quickened
properties:
  Details:
  - 'Cost: 3 Sorcery Points'
  - Toggleable
---

# Metamagic: Quickened Spell

**Metamagic: Quickened Spell** is a toggleable passive feature used by [Sorcerers](../../classes/sorcerer.md). This [Metamagic](../other/metamagic.md) ability allows Sorcerers to cast multiple [Spells](../../spells/spells.md) in a turn.

## Description

Spells that take an [Action](../../core-rules/resources.md) take a [Bonus Action](../../core-rules/resources.md) instead.

## Properties

- **Details**
  - Cost: 3 [Sorcery Points](../../core-rules/sorcery-point.md)
  - Toggleable

## Technical details

UID

`Metamagic_Quickened`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 3: [Sorcerer](../../classes/sorcerer.md)

Used by creatures:

- [Mizora](../../creatures/mizora.md)

## Brief preview

Can use [sorcery points](https://bg3.wiki/wiki/Sorcery_points) to cast spells requiring an [action](../../core-rules/resources.md) as a [bonus action](../../core-rules/resources.md) instead.
