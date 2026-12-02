---
id: demonspirit-aura
title_en: Demonspirit Aura
section: features/passive
source_url: https://bg3.wiki/wiki/Demonspirit_Aura
source_revision: 432261
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
- Toggleable passive features
uids:
- MAG_Zhentarim_Demonspirit_Gloves_Passive
properties:
  _: Toggleable
---

# Demonspirit Aura

**Demonspirit Aura** is a toggleable passive feature granted by the [Abyss Beckoners](https://bg3.wiki/wiki/Abyss_Beckoners). They impart [damage resistance](https://bg3.wiki/wiki/Resistance) to the wearer's summons at the risk of driving them [mad](https://bg3.wiki/wiki/Demonspirit_Madness).

## Description

The wearer's summoned creatures have [resistance](https://bg3.wiki/wiki/Resistance) to all damage except [Psychic](https://bg3.wiki/wiki/Psychic) damage.

At the start of the summoned creatures turn, it must succeed a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or be driven [Mad](https://bg3.wiki/wiki/Demonspirit_Madness).

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_Zhentarim_Demonspirit_Gloves_Passive`

Property flags: IsToggled, Temporary, ToggledDefaultOn

Stats functor context: `OnDamaged`, `OnStatusApplied`

## Condition: Demonspirit Aura

**[Demonspirit Aura](https://bg3.wiki/wiki/Demonspirit_Aura_(condition))**

- Affected entity's summoned creature has [Resistance](https://bg3.wiki/wiki/Resistance) to all damage except [Psychic](https://bg3.wiki/wiki/Psychic).
- At the start of the summoned creature's turn, it must succeed a [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or be driven [Mad](https://bg3.wiki/wiki/Demonspirit_Madness_(condition)).

## How to learn

Granted by the equipment:

- [Abyss Beckoners](https://bg3.wiki/wiki/Abyss_Beckoners)

## Notes

- Though not stated ingame, the aura is visible as a red circle; it emanates from the wearer with a AoE: 9 m (30 ft) Radius.
- Summoned creatures which are otherwise immune to [Charmed](https://bg3.wiki/wiki/Charmed) (such as [Calmed](https://bg3.wiki/wiki/Calmed) or [Aura of Devotion](https://bg3.wiki/wiki/Aura_of_Devotion_(condition))) cannot go [mad](https://bg3.wiki/wiki/Demonspirit_Madness).
