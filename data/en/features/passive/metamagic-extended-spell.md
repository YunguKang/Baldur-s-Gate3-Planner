---
id: metamagic-extended-spell
title_en: 'Metamagic: Extended Spell'
section: features/passive
source_url: https://bg3.wiki/wiki/Metamagic:_Extended_Spell
source_revision: 432848
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Toggleable passive features
- Metamagic
uids:
- Metamagic_Extended
properties:
  Details:
  - 'Cost: Sorcery Point'
  - Toggleable
---

# Metamagic: Extended Spell

**Metamagic: Extended Spell** is a toggleable passive feature used by [Sorcerers](https://bg3.wiki/wiki/Sorcerer). This [Metamagic](https://bg3.wiki/wiki/Metamagic) ability allows Sorcerers to extend the duration of magical effects caused by their [Spells](https://bg3.wiki/wiki/Spells).

## Description

Double the duration of [conditions](https://bg3.wiki/wiki/Condition), summons, and surfaces caused by spells.

## Properties

- **Details**
  - Cost: [Sorcery Point](https://bg3.wiki/wiki/Sorcery_Point)
  - Toggleable

## Technical details

UID

`Metamagic_Extended`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 2: [Sorcerer](https://bg3.wiki/wiki/Sorcerer)

Used by creatures:

- [Mizora](https://bg3.wiki/wiki/Mizora)

## Notes

- This will also double the duration or stacks of many condition riders not part of the spell itself. This includes, for example:
  - [Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity) from the [Hat of Fire Acuity](https://bg3.wiki/wiki/Hat_of_Fire_Acuity)
  - [Arcane Ward](https://bg3.wiki/wiki/Arcane_Ward) when a Sorcerer / Abjuration Wizard extends Abjuration spells
  - [Reverberation](https://bg3.wiki/wiki/Reverberation) from the [Spineshudder Amulet](https://bg3.wiki/wiki/Spineshudder_Amulet)

## Bugs

- This passive triggers upon use of [Burning Hands](https://bg3.wiki/wiki/Burning_Hands) when upcast to spell slot level 3 or above.

## Brief preview

Can use a [sorcery point](https://bg3.wiki/wiki/Sorcery_point) to increase the duration of a spell's effects.
