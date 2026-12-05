---
id: holy-fire-condition
title_en: Holy Fire (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Holy_Fire_(condition)
source_revision: 446486
source_lastmod: '2026-11-28T13:55:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BURNING_HOLY
- BURNING
---

# Holy Fire (condition)

**Holy Fire**

- Takes 1~4 [Radiant](../core-rules/damage-types/radiant.md) damage per turn.

## Technical details

UID

`BURNING_HOLY`

[Stack ID](../core-rules/conditions.md): `BURNING`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Sources of Holy Fire

- [Holy Fire](../core-rules/surfaces/holy-fire.md)
- [Lunar Smite](../spells/level-1/lunar-smite.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BURNING`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Burning](burning.md) | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Burning](burning-orthonic.md) | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Burning Fiercely](burning-fiercely.md) | • Takes 1d10 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| Holy Fire | • Takes 1~4 [Radiant](../core-rules/damage-types/radiant.md) damage per turn. |
| [Melting](melting.md) | • Takes 10d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Roiling Hellfire](roiling-hellfire.md) | • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Scorching Aura](scorching-aura.md) | • Attacks dealt by this entity deal a bonus 1d6 [Fire](../core-rules/damage-types/fire.md) damage unless it is made [Wet](wet.md). |
