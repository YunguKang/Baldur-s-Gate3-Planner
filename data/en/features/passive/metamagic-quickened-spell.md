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

**Metamagic: Quickened Spell** is a toggleable passive feature used by [Sorcerers](https://bg3.wiki/wiki/Sorcerer). This [Metamagic](https://bg3.wiki/wiki/Metamagic) ability allows Sorcerers to cast multiple [Spells](https://bg3.wiki/wiki/Spells) in a turn.

## Description

Spells that take an [Action](https://bg3.wiki/wiki/Resources#Action) take a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) instead.

## Properties

- **Details**
  - Cost: 3 [Sorcery Points](https://bg3.wiki/wiki/Sorcery_Point)
  - Toggleable

## Technical details

UID

`Metamagic_Quickened`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 3: [Sorcerer](https://bg3.wiki/wiki/Sorcerer)

Used by creatures:

- [Mizora](https://bg3.wiki/wiki/Mizora)

## Brief preview

Can use [sorcery points](https://bg3.wiki/wiki/Sorcery_points) to cast spells requiring an [action](https://bg3.wiki/wiki/Action) as a [bonus action](https://bg3.wiki/wiki/Bonus_action) instead.
