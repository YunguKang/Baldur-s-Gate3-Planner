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

[Cantrips](../../spells/lists/list-of-cantrips.md) that cost an [Action](../../core-rules/resources.md) cost a [Bonus Action](../../core-rules/resources.md) instead. This effect can be used once per [Short Rest](../../core-rules/resting.md).

## Properties

- **Details**

- Recharge: [Short rest](../../core-rules/resting.md)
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

Duration: Until [long rest](../../core-rules/resting.md)

- [Cantrips](../../spells/lists/list-of-cantrips.md) that cost an [Action](../../core-rules/resources.md) cost a [Bonus Action](../../core-rules/resources.md) instead.

## How to learn

Granted by the equipment:

- [Quickspell Gloves](../../equipment/handwear/quickspell-gloves.md)
