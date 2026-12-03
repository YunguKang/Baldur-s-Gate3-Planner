---
id: grappled
title_en: Grappled
section: conditions
source_url: https://bg3.wiki/wiki/Grappled
source_revision: 444603
source_lastmod: '2026-11-28T13:57:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Unobtainable
- Has status groups
- Has status properties
- Bugs
- Conditions
uids:
- GRAPPLED
---

# Grappled

|  | This article is about content – such as characters, quests, items, or mechanics – that **does not appear in normal gameplay** as of Patch 8, but can still be accessed through third party tools. |
|---|---|

> This article is about an unimplemented Grappled condition. For other uses, see [Grapple (disambiguation)](../disambiguation/grapple-disambiguation.md).

**Grappled**

- Affected entity is [incapacitated](technical/incapacitated-status-group.md) and cannot be damaged while held within the grapple. [Help](../features/actions/help.md) it to free it!

[Incapacitated](technical/incapacitated-status-group.md)

## Technical details

UID

`GRAPPLED`

[Status groups](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md)

[More properties](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Bugs

This condition cannot actually be removed by the help action, as it is not targeted by `Target_Help`.[*verify*]
