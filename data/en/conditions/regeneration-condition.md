---
id: regeneration-condition
title_en: Regeneration (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Regeneration_(condition)
source_revision: 447696
source_lastmod: '2026-11-28T13:54:38Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions
uids:
- WOOD_WOAD_REGENERATION, WOOD_WOAD_REGENERATION_SUMMON:Used by player summons
---

# Regeneration (condition)

**Regeneration**

- The [Wood Woad](../creatures/wood-woad.md) regains 10 [Hit Points](../core-rules/hit-points.md) if it walks through a vine surface, unless it recently took [Fire](../core-rules/damage-types/fire.md) damage.

## Technical details

[Stack ID](../core-rules/conditions.md): `WOOD_WOAD_REGENERATION, WOOD_WOAD_REGENERATION_SUMMON:Used by player summons`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [ForceOverhead](technical/status-properties-forceoverhead.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Sources of Regeneration

- [Regeneration](../features/passive/regeneration.md)

## Creatures with Regeneration

- [Wood Woad](../creatures/wood-woad.md)
