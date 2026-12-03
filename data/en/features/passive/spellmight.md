---
id: spellmight
title_en: Spellmight
section: features/passive
source_url: https://bg3.wiki/wiki/Spellmight
source_revision: 433184
source_lastmod: '2026-11-28T13:22:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
- Toggleable passive features
uids:
- MAG_Arcanist_Gloves_Passive
properties:
  _: Toggleable
---

# Spellmight

**Spellmight** is a toggleable passive feature. It allows a caster to infuse their attack spells with additional power at the expense of accuracy, dealing additional damage if they hit.

## Description

When casting a spell that requires an [Attack Roll](../../core-rules/attacks.md), you can take a -5 penalty to the roll to deal an additional 1d8 damage.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_Arcanist_Gloves_Passive`

Property flags: Highlighted, IsToggled, Temporary, ToggledDefaultAddToHotbar, ToggledDefaultOn

## How to learn

Granted by the equipment:

- [Spellmight Gloves](../../equipment/handwear/spellmight-gloves.md)

## Notes

- This features applies to spells and cantrips with multiple rays, such as [Scorching Ray](../../spells/level-2/scorching-ray.md) and [Eldritch Blast](../../spells/level-0/eldritch-blast.md).

## Bugs

- The **Spellmight** passive will add its damage bonus to any melee weapon attack that counts as a spell (all [smite](../../spells/other/smite.md) spells except [Divine Smite](../actions/divine-smite.md)) yet not apply the -5 to hit penalty.
