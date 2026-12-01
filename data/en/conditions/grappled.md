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

> This article is about an unimplemented Grappled condition. For other uses, see [Grapple (disambiguation)](https://bg3.wiki/wiki/Grapple_(disambiguation)).

**Grappled**

- Affected entity is [incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group)) and cannot be damaged while held within the grapple. [Help](../features/actions/help.md) it to free it!

[Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group))

## Technical details

UID

`GRAPPLED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Incapacitated](https://bg3.wiki/wiki/SG_Incapacitated), [SG_Condition](https://bg3.wiki/wiki/SG_Condition)

[More properties](https://bg3.wiki/wiki/Status_properties): [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn), [TickingWithSource](https://bg3.wiki/wiki/Status_properties/TickingWithSource)

## Bugs

This condition cannot actually be removed by the help action, as it is not targeted by `Target_Help`.[*verify*]
