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

> This article is about the condition applied by [Confusion Ray](https://bg3.wiki/wiki/Confusion_Ray). For the condition applied by Timmask Spores, see [Befuddled (Timmask Spores)](https://bg3.wiki/wiki/Befuddled_(Timmask_Spores)).

**Befuddled**

- Affected entity can't control its actions and wanders around without direction.

## Technical details

UID

`CONFUSION_RAY`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Stunned](https://bg3.wiki/wiki/SG_Stunned), [SG_Condition](https://bg3.wiki/wiki/SG_Condition)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[More properties](https://bg3.wiki/wiki/Status_properties): [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat), [OverheadOnTurn](https://bg3.wiki/wiki/Status_properties/OverheadOnTurn)

## Bugs

- This condition uses [Pacified](https://bg3.wiki/wiki/Pacified) (`PACIFYING_SPORES`) instead of [Befuddled](https://bg3.wiki/wiki/Befuddled_(Timmask_Spores)) (`TIMMASK_SPORES`) as a parent. As a result, affected characters are stunned rather than behaving as if they were confused.

## Sources of Befuddled

- [Confusion Ray](https://bg3.wiki/wiki/Confusion_Ray)
