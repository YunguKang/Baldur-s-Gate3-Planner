---
id: quickspell-flinger
title_en: Quickspell Flinger
section: features/passive
source_url: https://bg3.wiki/wiki/Quickspell_Flinger
source_revision: 432990
source_lastmod: '2026-11-28T13:25:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
- Toggleable passive features
uids:
- MAG_Warlock_Quickened_Cantrips_Passive
properties:
  _:
  - 'Recharge: Short rest'
  - Toggleable
---

# Quickspell Flinger

**Quickspell Flinger** is a toggleable passive feature that allows the wearer to cast a cantrip as a bonus action.

## Description

[Cantrips](https://bg3.wiki/wiki/Cantrip) that cost an [Action](https://bg3.wiki/wiki/Resources#Action) cost a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) instead. This effect can be used once per [Short Rest](https://bg3.wiki/wiki/Short_Rest).

## Properties

- **Details**

- Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
- Toggleable

## Technical details

UID

`MAG_Warlock_Quickened_Cantrips_Passive`

Property flags: IsToggled, OncePerShortRest, Temporary

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnShortRest`

Stats functor context: `OnCast`

Toggle off context: `OnCastResolved`

## Condition: Quickspell Flinger

**[Quickspell Flinger](https://bg3.wiki/wiki/Quickspell_Flinger_(condition))**

Duration: Until [long rest](https://bg3.wiki/wiki/Long_rest)

- [Cantrips](https://bg3.wiki/wiki/Cantrip) that cost an [Action](https://bg3.wiki/wiki/Resources#Action) cost a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) instead.

## How to learn

Granted by the equipment:

- [Quickspell Gloves](https://bg3.wiki/wiki/Quickspell_Gloves)
