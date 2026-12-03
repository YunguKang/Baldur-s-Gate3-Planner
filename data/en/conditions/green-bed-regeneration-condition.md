---
id: green-bed-regeneration-condition
title_en: Green Bed Regeneration (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Green_Bed_Regeneration_(condition)
source_revision: 435604
source_lastmod: '2026-11-28T13:56:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions
uids:
- MAG_DRUID_FOREST_REGENERATION
- MAG_DRUID_FOREST_REGENERATION
---

# Green Bed Regeneration (condition)

**Green Bed Regeneration**

- When starting your turn on [Plant Growth Surface](overgrown-foliage.md) or [Vine Surface](difficult-terrain-vines.md) regain 1d4 [Hit Points](../core-rules/hit-points.md).

## Technical details

UID

`MAG_DRUID_FOREST_REGENERATION`

[Stack ID](../core-rules/conditions.md): `MAG_DRUID_FOREST_REGENERATION`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md), [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisablePortraitIndicator](technical/status-properties-disableportraitindicator.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## Notes

The description is slightly misleading, as it only requires standing on either a [Twisting Vines](../core-rules/surfaces/twisting-vines.md) or [Plant Growth](../core-rules/surfaces/plant-growth-surface.md) surface to trigger the healing rather than having the specific conditions slowing movement associated with them. The conditions can be safely negated with anything that provides immunity to [Difficult Terrain](technical/difficult-terrain-status-group.md) while keeping the healing aspect of this condition.

## Sources of Green Bed Regeneration

- [Green Bed Regeneration](../features/passive/green-bed-regeneration.md)
