---
id: lycanthropic-fury
title_en: Lycanthropic Fury
section: conditions
source_url: https://bg3.wiki/wiki/Lycanthropic_Fury
source_revision: 443954
source_lastmod: '2026-11-28T13:57:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Conditions without sources
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
uids:
- WEREWOLF_RAGE
- WEREWOLF_RAGE
---

# Lycanthropic Fury

**Lycanthropic Fury**

- Your [Strength](https://bg3.wiki/wiki/Strength) is increased by 4 and [Armour Class](https://bg3.wiki/wiki/Armour_Class) is reduced by 2.

Rage ends early if the barbarian hasn't attacked an enemy or taken damage since their last turn.

## Technical details

UID

`WEREWOLF_RAGE`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `WEREWOLF_RAGE`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Rage](https://bg3.wiki/wiki/SG_Rage), [SG_RemoveOnRespec](https://bg3.wiki/wiki/SG_RemoveOnRespec)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[More properties](https://bg3.wiki/wiki/Status_properties): [UnavailableInActiveRoll](https://bg3.wiki/wiki/Status_properties/UnavailableInActiveRoll)

## Bugs

- [Werewolves](https://bg3.wiki/wiki/Werewolf_(creature)) are supposed to receive this condition when they are damaged and reduced below 30% hit points, but due to a context error, it instead requires the *attacker* to be below 30% hit points.
- The tooltip references [barbarians](https://bg3.wiki/wiki/Barbarians) and ending [Rage](https://bg3.wiki/wiki/Rage_(condition)) early, none of which apply to this condition.
