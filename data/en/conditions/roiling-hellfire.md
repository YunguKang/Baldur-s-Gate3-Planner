---
id: roiling-hellfire
title_en: Roiling Hellfire
section: conditions
source_url: https://bg3.wiki/wiki/Roiling_Hellfire
source_revision: 446488
source_lastmod: '2026-11-28T13:54:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- BURNING_HELLFIRE
- BURNING
---

# Roiling Hellfire

**Roiling Hellfire**

- Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../core-rules/damage-types/fire.md) damage per turn.

Hellfire ignores [resistance](../core-rules/resistances.md) and [immunity](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.

## Technical details

UID

`BURNING_HELLFIRE`

[Stack ID](../core-rules/conditions.md): `BURNING`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Bugs

- This condition does not inherently ignore resistance and immunity, depending on the condition's source.

## Sources of Roiling Hellfire

- [Hellfire](../core-rules/surfaces/hellfire.md)
- [Hellfire Exhaust](../features/actions/hellfire-exhaust.md)
- [Hellflame Cleave](../spells/level-0/hellflame-cleave.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BURNING`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Burning](burning.md) | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Burning](burning-orthonic.md) | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Burning Fiercely](burning-fiercely.md) | • Takes 1d10 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Holy Fire](holy-fire-condition.md) | • Takes 1~4 [Radiant](../core-rules/damage-types/radiant.md) damage per turn. |
| [Melting](melting.md) | • Takes 10d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| Roiling Hellfire | • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Scorching Aura](scorching-aura.md) | • Attacks dealt by this entity deal a bonus 1d6 [Fire](../core-rules/damage-types/fire.md) damage unless it is made [Wet](wet.md). |
