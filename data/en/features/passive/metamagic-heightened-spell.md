---
id: metamagic-heightened-spell
title_en: 'Metamagic: Heightened Spell'
section: features/passive
source_url: https://bg3.wiki/wiki/Metamagic:_Heightened_Spell
source_revision: 432849
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
- Toggleable passive features
- Metamagic
uids:
- Metamagic_Heightened
properties:
  Details:
  - 'Cost: 3 Sorcery Points'
  - Toggleable
---

# Metamagic: Heightened Spell

**Metamagic: Heightened Spell** is a toggleable passive feature used by [Sorcerers](../../classes/sorcerer.md). This [Metamagic](../other/metamagic.md) ability allows Sorcerers to empower the magical effects of their [Spells](../../spells/spells.md), making it harder for targeted creatures to resist the spell.

## Description

Targets of spells that require [saving throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md) on their first saving throw.

## Properties

- **Details**
  - Cost: 3 [Sorcery Points](../../core-rules/sorcery-point.md)
  - Toggleable

## Technical details

UID

`Metamagic_Heightened`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 3: [Sorcerer](../../classes/sorcerer.md)

Used by creatures:

- [Metamage Persecutor](https://bg3.wiki/wiki/Metamage_Persecutor), [Mizora](../../creatures/mizora.md)

## Brief preview

Can use [sorcery points](https://bg3.wiki/wiki/Sorcery_points) to incur [disadvantage](../../core-rules/advantage.md) on a spell target's [saving throw](../../core-rules/saving-throws.md).
