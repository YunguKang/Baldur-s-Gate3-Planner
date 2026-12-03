---
id: heat-convergence
title_en: Heat Convergence
section: features/passive
source_url: https://bg3.wiki/wiki/Heat_Convergence
source_revision: 432629
source_lastmod: '2026-11-28T13:22:29Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Toggleable passive features
uids:
- MAG_Fire_Heat_Convergence_Passive
properties:
  _: Toggleable
---

# Heat Convergence

**Heat Convergence** is a toggleable passive feature available to entities with the [Heat](https://bg3.wiki/wiki/Heat) condition. It allows them to consume all turns of [Heat](https://bg3.wiki/wiki/Heat) to deal extra Fire damage on their next spell or attack.

## Description

Consume your [Heat](https://bg3.wiki/wiki/Heat) to fuel a powerful attack.

The next time you deal Fire damage, you deal an additional 1 [Fire](https://bg3.wiki/wiki/Fire) damage for every turn of [Heat](https://bg3.wiki/wiki/Heat) remaining.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_Fire_Heat_Convergence_Passive`

Property flags: Highlighted, IsToggled, Temporary

Stats functor context: `OnDamage`

## Condition: Heat Convergence

**[Heat Convergence](https://bg3.wiki/wiki/Heat_Convergence_(condition))**

- The next time the affected entity deals Fire damage, it deals an additional 1 for every turn of [Heat](https://bg3.wiki/wiki/Heat) still affecting them.

## How to learn

Other ways to learn:

- Granted by the [Heat](https://bg3.wiki/wiki/Heat) condition.

## Notes

- Spells that hit multiple times, such as [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray), will consume [Heat](https://bg3.wiki/wiki/Heat) on the first hit and deal extra damage **only** on that first hit.
- Area of effect spells, such as [Fireball](https://bg3.wiki/wiki/Fireball), will deal the bonus damage to all affected targets.
