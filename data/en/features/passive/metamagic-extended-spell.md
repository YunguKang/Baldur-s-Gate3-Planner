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

**Metamagic: Extended Spell** is a toggleable passive feature used by [Sorcerers](../../classes/sorcerer.md). This [Metamagic](../other/metamagic.md) ability allows Sorcerers to extend the duration of magical effects caused by their [Spells](../../spells/spells.md).

## Description

Double the duration of [conditions](../../core-rules/conditions.md), summons, and surfaces caused by spells.

## Properties

- **Details**
  - Cost: [Sorcery Point](../../core-rules/sorcery-point.md)
  - Toggleable

## Technical details

UID

`Metamagic_Extended`

Property flags: IsToggled, MetaMagic, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Classes:

- Class level 2: [Sorcerer](../../classes/sorcerer.md)

Used by creatures:

- [Mizora](../../creatures/mizora.md)

## Notes

- This will also double the duration or stacks of many condition riders not part of the spell itself. This includes, for example:
  - [Arcane Acuity](../../conditions/arcane-acuity.md) from the [Hat of Fire Acuity](../../equipment/headwear/hat-of-fire-acuity.md)
  - [Arcane Ward](arcane-ward.md) when a Sorcerer / Abjuration Wizard extends Abjuration spells
  - [Reverberation](../../conditions/reverberation.md) from the [Spineshudder Amulet](../../equipment/amulets/spineshudder-amulet.md)

## Bugs

- This passive triggers upon use of [Burning Hands](../../spells/level-1/burning-hands.md) when upcast to spell slot level 3 or above.

## Brief preview

Can use a [sorcery point](https://bg3.wiki/wiki/Sorcery_point) to increase the duration of a spell's effects.
