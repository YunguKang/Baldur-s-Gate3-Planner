---
id: potion-of-angelic-slumber-condition
title_en: Potion of Angelic Slumber (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Potion_of_Angelic_Slumber_(condition)
source_revision: 447598
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- ALCH_POTION_REST_SLEEP_GREATER
- SLEEP
---

# Potion of Angelic Slumber (condition)

**Potion of Angelic Slumber**

- Affected entity falls asleep for 2 rounds. When it wakes up, it receives the effects of a [Long Rest](../core-rules/resting.md). If interrupted before the duration expires, the effects do not apply.

[Unconscious](technical/unconscious-status-group.md)

## Technical details

UID

`ALCH_POTION_REST_SLEEP_GREATER`

[Stack ID](../core-rules/conditions.md): `SLEEP`

[Status groups](../core-rules/status-groups.md): [SG_Unconscious](technical/unconscious-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Sleeping](technical/sg-sleeping.md)

[More properties](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Sources of Potion of Angelic Slumber

- [Potion of Angelic Slumber](../items/consumables/potion-of-angelic-slumber.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SLEEP`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Potion of Angelic Relief](potion-of-angelic-relief.md) | • Affected entity falls asleep for 2 rounds. When it wakes up, it receives the effects of a [Short Rest](../core-rules/resting.md) and all 1st and 2nd level spell slots are restored.<br>• If interrupted before the duration expires, the effects will not apply. |
| Potion of Angelic Slumber | • Affected entity falls asleep for 2 rounds. When it wakes up, it receives the effects of a [Long Rest](../core-rules/resting.md). If interrupted before the duration expires, the effects do not apply. |
