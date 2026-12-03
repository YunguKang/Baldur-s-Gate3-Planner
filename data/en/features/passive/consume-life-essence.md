---
id: consume-life-essence
title_en: Consume Life Essence
section: features/passive
source_url: https://bg3.wiki/wiki/Consume_Life_Essence
source_revision: 432188
source_lastmod: '2026-11-28T13:26:54Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Toggleable passive features
uids:
- MAG_GreaterNecromancyStaff_CosumeLifeEssence_Passive
properties:
  _: Toggleable
---

# Consume Life Essence

**Consume Life Essence** is a passive feature granted by the [Life Essence](../../conditions/life-essence.md) condition.

## Description

Consume the life essence that you have collected to cast any Necromancy spell without consuming a [spell slot](../../spells/spells.md).

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_GreaterNecromancyStaff_CosumeLifeEssence_Passive`

Property flags: Highlighted, IsToggled, Temporary, ToggledDefaultAddToHotbar

Stats functor context: `OnCast`

Toggle off context: `OnCastResolved`

## Condition: Life Essence Active

**[Life Essence Active](../../conditions/life-essence-active.md)**

- Affected entity next Necromancy spell can be cast without consuming a [spell slot](../../spells/spells.md).

## How to learn

*(Information not yet added.)*

## Notes

- Previously, using **Consume Life Essence** did not actually remove the [Life Essence](../../conditions/life-essence.md) condition. This meant you could cast an unlimited number of Necromancy spells without consuming any spell slots. This behaviour has been fixed as of Patch 6.
