---
id: well-liked-and-well-fortified
title_en: Well-Liked and Well-Fortified
section: features/passive
source_url: https://bg3.wiki/wiki/Well-Liked_and_Well-Fortified
source_revision: 433448
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_CharismaCaster_TempHP_Passive
---

# Well-Liked and Well-Fortified

**Well-Liked and Well-Fortified** is a passive feature that continuously grants temporary hp.

## Description

At the beginning of the wearer's turn, the robe activates, granting them [Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to their [Charisma](https://bg3.wiki/wiki/Charisma) Modifier.

## Technical details

UID

`MAG_CharismaCaster_TempHP_Passive`

## Condition: Temporary Hit Points (Well-Liked and Well-Fortified)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(Well-Liked_and_Well-Fortified))**

- Well-Liked and Well-Fortified: instead of dying, you have gained [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to your Charisma modifier.

## How to learn

Granted by the equipment:

- [Potent Robe](https://bg3.wiki/wiki/Potent_Robe)

## Bugs

- The temporary hit points from **Well-Liked and Well-Fortified** only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points that have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
