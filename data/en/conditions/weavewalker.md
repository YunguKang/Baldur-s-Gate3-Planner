---
id: weavewalker
title_en: Weavewalker
section: conditions
source_url: https://bg3.wiki/wiki/Weavewalker
source_revision: 445684
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- FREEDOM_OF_MOVEMENT
---

# Weavewalker

**Weavewalker**

- One must remove all obstacles to follow one's destiny - [Arabella's](../creatures/arabella.md) favour grants affected creatures the benefits of [Freedom of Movement](freedom-of-movement-condition.md).
- The affected creature's [Movement Speed](../core-rules/resources.md) cannot be reduced by [Difficult Terrain](difficult-terrain.md), spells or magical effects.
- The affected creature cannot be [Paralysed](paralysed.md) or [Restrained](restrained.md).

## Technical details

[Stack ID](../core-rules/conditions.md): `FREEDOM_OF_MOVEMENT`

[Status groups](../core-rules/status-groups.md): [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[More properties](../core-rules/conditions.md): [ApplyToDead](technical/status-properties-applytodead.md)

## Notes

- This condition is granted to the full party upon reaching the [High Hall Courtyard](https://bg3.wiki/wiki/High_Hall_Courtyard) during the final stages of the quest [Confront the Elder Brain](../quests/confront-the-elder-brain.md), as a reward by gaining Arabella as an ally during [Gather Your Allies](../quests/gather-your-allies-quest.md).

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `FREEDOM_OF_MOVEMENT`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Freedom of Movement](freedom-of-movement-condition.md) | • The affected creature's [Movement Speed](../core-rules/resources.md) cannot be reduced by [Difficult Terrain](technical/difficult-terrain-status-group.md), spells or magical effects.<br>• The affected creature cannot be [Paralyzed](technical/paralyzed-status-group.md) or [Restrained](technical/restrained-status-group.md). |
| Weavewalker | • One must remove all obstacles to follow one's destiny - [Arabella's](../creatures/arabella.md) favour grants affected creatures the benefits of [Freedom of Movement](freedom-of-movement-condition.md).<br>• The affected creature's [Movement Speed](../core-rules/resources.md) cannot be reduced by [Difficult Terrain](difficult-terrain.md), spells or magical effects.<br>• The affected creature cannot be [Paralysed](paralysed.md) or [Restrained](restrained.md). |
