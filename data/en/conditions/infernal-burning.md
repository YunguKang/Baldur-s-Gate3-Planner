---
id: infernal-burning
title_en: Infernal Burning
section: conditions
source_url: https://bg3.wiki/wiki/Infernal_Burning
source_revision: 446481
source_lastmod: '2026-11-28T13:54:41Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions
uids:
- HAV_MAG_INFERNAL_FIRE
- HAV_MAG_INFERNAL_FIRE
---

# Infernal Burning

> Not to be confused with [Burning](burning.md) and [Burning (Orthonic)](burning-orthonic.md)

**Infernal Burning**

- Affected entity takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage on their turn and cannot recover [hit points](../core-rules/hit-points.md).

## Technical details

UID

`HAV_MAG_INFERNAL_FIRE`

[Stack ID](../core-rules/conditions.md): `HAV_MAG_INFERNAL_FIRE`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- This condition cannot be removed with the [Help](../features/actions/help.md) action, using a [Potion of Healing](../items/consumables/potion-of-healing.md), or becoming [Wet](wet.md).
- The spell description from `Projectile_HAV_InfernalFire`, which is the source of this condition, refers to this condition as "Fiendish Fire".

## Sources of Infernal Burning

- [Orthon Explosive](../items/consumables/orthon-explosive.md)
- [Hell's Furnace](../features/actions/hells-furnace.md)
