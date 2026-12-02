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

**Metamagic: Heightened Spell** is a toggleable passive feature used by [Sorcerers](https://bg3.wiki/wiki/Sorcerer). This [Metamagic](https://bg3.wiki/wiki/Metamagic) ability allows Sorcerers to empower the magical effects of their [Spells](https://bg3.wiki/wiki/Spells), making it harder for targeted creatures to resist the spell.

## Description

Targets of spells that require [saving throws](https://bg3.wiki/wiki/Saving_throws) have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on their first saving throw.

## Properties

- **Details**
  - Cost: 3 [Sorcery Points](https://bg3.wiki/wiki/Sorcery_Point)
  - Toggleable

## Technical details

UID

`Metamagic_Heightened`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 3: [Sorcerer](https://bg3.wiki/wiki/Sorcerer)

Used by creatures:

- [Metamage Persecutor](https://bg3.wiki/wiki/Metamage_Persecutor), [Mizora](https://bg3.wiki/wiki/Mizora)

## Brief preview

Can use [sorcery points](https://bg3.wiki/wiki/Sorcery_points) to incur [disadvantage](https://bg3.wiki/wiki/Disadvantage) on a spell target's [saving throw](https://bg3.wiki/wiki/Saving_throw).
