---
id: gossamer-tomb-condition
title_en: Gossamer Tomb (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Gossamer_Tomb_(condition)
source_revision: 446801
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Honour mode
- Has status groups
- Bugs
- Conditions
uids:
- FOR_SPIDERQUEEN_SILKTOMB
- FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_LARGE
- FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_MEDIUM
- FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_SMALL
- FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_LARGE
- FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_SMALL
- FOR_SPIDERQUEEN_SILKTOMB
---

# Gossamer Tomb (condition)

This page is about content exclusive to [Honour mode](../core-rules/difficulty.md).

**Gossamer Tomb**

- This creature is entombed in [Infested](infested-ettercap.md) spider silk, and cannot move or take actions. Unless the silk is removed with [Acid](../core-rules/damage-types/acid.md) or [Fire](../core-rules/damage-types/fire.md) damage, it will explode, dealing 10d8 [Poison](../core-rules/damage-types/poison.md)*[See: Bugs]* to the entombed creature.

[Incapacitated](technical/incapacitated-status-group.md)

## Technical details

UIDs

`FOR_SPIDERQUEEN_SILKTOMB`

`FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_LARGE`

`FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_MEDIUM`

`FOR_SPIDERQUEEN_SILKTOMB_ANIMAL_SMALL`

`FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_LARGE`

`FOR_SPIDERQUEEN_SILKTOMB_HUMANOID_SMALL`

[Stack ID](../core-rules/conditions.md): `FOR_SPIDERQUEEN_SILKTOMB`

[Status groups](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

## Bugs

- Due to a typo, this condition actually deals 10d8 [Poison](../core-rules/damage-types/poison.md) instead of 8d10 [Poison](../core-rules/damage-types/poison.md).

## Sources of Gossamer Tomb

- [Gossamer Tomb](../features/actions/gossamer-tomb.md)
