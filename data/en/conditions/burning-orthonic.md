---
id: burning-orthonic
title_en: Burning (Orthonic)
section: conditions
source_url: https://bg3.wiki/wiki/Burning_(Orthonic)
source_revision: 446483
source_lastmod: '2026-11-28T13:57:12Z'
retrieved: '2026-12-01'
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
- MAG_INFERNAL_BURNING
- BURNING
---

# Burning (Orthonic)

> Not to be confused with [Burning](burning.md) and [Infernal Burning](https://bg3.wiki/wiki/Infernal_Burning)

**Burning**

- Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn.

## Technical details

UID

`MAG_INFERNAL_BURNING`

[Stack ID](../core-rules/conditions.md): `BURNING`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Surface](https://bg3.wiki/wiki/SG_Surface), [SG_Light](https://bg3.wiki/wiki/SG_Light)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- Unlike [Burning](burning.md), this condition cannot be removed with the [Help](../features/actions/help.md) action, using a [Potion of Healing](../items/consumables/potion-of-healing.md), or becoming [Wet](wet.md).
- In-game, this condition displays the same as Burning. This wiki page labels it as "Orthonic" because both explosives that inflict it use [Fiendish Flameblast](https://bg3.wiki/wiki/Fiendish_Flameblast) upon exploding, which has the internal name `Projectile_MineExplosion_Orthon`. Using the label "Infernal" from the condition's own internal name of `MAG_INFERNAL_BURNING` is too similar to the distinct condition [Infernal Burning](https://bg3.wiki/wiki/Infernal_Burning).

## Sources of Burning

- [Infernal Retribution](../features/passive/infernal-retribution.md)
- [Fiendish Flameblast](https://bg3.wiki/wiki/Fiendish_Flameblast)

## Conditions with the same stack ID

Conditions with the

stack ID

BURNING

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Burning](burning.md) | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| Burning | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Burning Fiercely](burning-fiercely.md) | • Takes 1d10 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Holy Fire](https://bg3.wiki/wiki/Holy_Fire_(condition)) | • Takes 1~4 [Radiant](../core-rules/damage-types/radiant.md) damage per turn. |
| [Melting](https://bg3.wiki/wiki/Melting) | • Takes 10d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Roiling Hellfire](roiling-hellfire.md) | • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Scorching Aura](https://bg3.wiki/wiki/Scorching_Aura) | • Attacks dealt by this entity deal a bonus 1d6 [Fire](../core-rules/damage-types/fire.md) damage unless it is made [Wet](wet.md). |
