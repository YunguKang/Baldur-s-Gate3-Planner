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

- Your [Strength](../core-rules/abilities/strength.md) is increased by 4 and [Armour Class](../core-rules/armour-class.md) is reduced by 2.

Rage ends early if the barbarian hasn't attacked an enemy or taken damage since their last turn.

## Technical details

UID

`WEREWOLF_RAGE`

[Stack ID](../core-rules/conditions.md): `WEREWOLF_RAGE`

[Status groups](../core-rules/status-groups.md): [SG_Rage](technical/sg-rage.md), [SG_RemoveOnRespec](technical/sg-removeonrespec.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [UnavailableInActiveRoll](technical/status-properties-unavailableinactiveroll.md)

## Bugs

- [Werewolves](../creatures/werewolf-creature.md) are supposed to receive this condition when they are damaged and reduced below 30% hit points, but due to a context error, it instead requires the *attacker* to be below 30% hit points.
- The tooltip references [barbarians](https://bg3.wiki/wiki/Barbarians) and ending [Rage](rage-condition.md) early, none of which apply to this condition.
