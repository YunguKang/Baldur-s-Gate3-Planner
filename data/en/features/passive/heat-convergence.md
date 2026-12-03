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

**Heat Convergence** is a toggleable passive feature available to entities with the [Heat](../../conditions/heat.md) condition. It allows them to consume all turns of [Heat](../../conditions/heat.md) to deal extra Fire damage on their next spell or attack.

## Description

Consume your [Heat](../../conditions/heat.md) to fuel a powerful attack.

The next time you deal Fire damage, you deal an additional 1 [Fire](../../core-rules/damage-types/fire.md) damage for every turn of [Heat](../../conditions/heat.md) remaining.

## Properties

- **Details**

- Toggleable

## Technical details

UID

`MAG_Fire_Heat_Convergence_Passive`

Property flags: Highlighted, IsToggled, Temporary

Stats functor context: `OnDamage`

## Condition: Heat Convergence

**[Heat Convergence](../../conditions/heat-convergence-condition.md)**

- The next time the affected entity deals Fire damage, it deals an additional 1 for every turn of [Heat](../../conditions/heat.md) still affecting them.

## How to learn

Other ways to learn:

- Granted by the [Heat](../../conditions/heat.md) condition.

## Notes

- Spells that hit multiple times, such as [Scorching Ray](../../spells/level-2/scorching-ray.md), will consume [Heat](../../conditions/heat.md) on the first hit and deal extra damage **only** on that first hit.
- Area of effect spells, such as [Fireball](../../spells/level-3/fireball.md), will deal the bonus damage to all affected targets.
