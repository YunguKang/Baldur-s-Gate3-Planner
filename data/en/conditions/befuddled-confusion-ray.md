---
id: befuddled-confusion-ray
title_en: Befuddled (Confusion Ray)
section: conditions
source_url: https://bg3.wiki/wiki/Befuddled_(Confusion_Ray)
source_revision: 446247
source_lastmod: '2026-11-28T13:57:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- CONFUSION_RAY
---

# Befuddled (Confusion Ray)

> This article is about the condition applied by [Confusion Ray](../features/actions/confusion-ray.md). For the condition applied by Timmask Spores, see [Befuddled (Timmask Spores)](befuddled-timmask-spores.md).

**Befuddled**

- Affected entity can't control its actions and wanders around without direction.

## Technical details

UID

`CONFUSION_RAY`

[Status groups](../core-rules/status-groups.md): [SG_Stunned](https://bg3.wiki/wiki/SG_Stunned), [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Bugs

- This condition uses [Pacified](pacified.md) (`PACIFYING_SPORES`) instead of [Befuddled](befuddled-timmask-spores.md) (`TIMMASK_SPORES`) as a parent. As a result, affected characters are stunned rather than behaving as if they were confused.

## Sources of Befuddled

- [Confusion Ray](../features/actions/confusion-ray.md)
