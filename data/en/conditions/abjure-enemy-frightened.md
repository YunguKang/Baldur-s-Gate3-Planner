---
id: abjure-enemy-frightened
title_en: 'Abjure Enemy: Frightened'
section: conditions
source_url: https://bg3.wiki/wiki/Abjure_Enemy:_Frightened
source_revision: 441957
source_lastmod: '2026-11-28T13:55:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- ABJURE_ENEMY_FRIGHT
- FRIGHTENED
---

# Abjure Enemy: Frightened

**Abjure Enemy: Frightened**

- The affected creature cannot move. Frightened creatures also have [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).

[Frightened](technical/frightened-status-group.md)

## Technical details

UID

`ABJURE_ENEMY_FRIGHT`

[Stack ID](../core-rules/conditions.md): `FRIGHTENED`

[Status groups](../core-rules/status-groups.md): [SG_Frightened](technical/frightened-status-group.md), [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Sources of Abjure Enemy: Frightened

- [Abjure Enemy](../features/actions/abjure-enemy.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `FRIGHTENED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Abjure Enemy: Frightened | • The affected creature cannot move. Frightened creatures also have [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md). |
| [Frightened](frightened-mortal-reminder.md) | • Cannot move. Frightened entities also have [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md). |
| [Frightened](frightened.md) | • Cannot move. Frightened entities also have [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md). |
