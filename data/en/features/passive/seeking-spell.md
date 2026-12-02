---
id: seeking-spell
title_en: Seeking Spell
section: features/passive
source_url: https://bg3.wiki/wiki/Seeking_Spell
source_revision: 433093
source_lastmod: '2026-11-28T13:25:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
- Toggleable passive features
uids:
- MAG_Sorcerer_MM_SeekingSpell
properties:
  _: Toggleable
---

# Seeking Spell

**Seeking Spell** is a toggleable passive feature that grants the ability to use a sorcery point to get advantage on a spell attack roll.

## Description

When you make a [Spell Attack Roll](../../core-rules/attacks.md), you can spend a [Sorcery Point](../../core-rules/sorcery-point.md) to gain [Advantage](../../core-rules/advantage.md). This costs 1 Sorcery Point per spell slot Level. [Cantrips](../../spells/lists/list-of-cantrips.md) cost 1 Sorcery Point.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_Sorcerer_MM_SeekingSpell`

Property flags: IsToggled, Temporary, ToggledDefaultAddToHotbar

Enabled context: `OnActionResourcesChanged`, `OnCastResolved`, `OnLongRest`

Toggle off context: `OnCastResolved`

## How to learn

Granted by the equipment:

- [Spellseeking Gloves](../../equipment/handwear/spellseeking-gloves.md)
