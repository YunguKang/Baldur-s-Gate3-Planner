---
id: command-halt-condition
title_en: 'Command: Halt (condition)'
section: conditions
source_url: https://bg3.wiki/wiki/Command:_Halt_(condition)
source_revision: 446394
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- COMMAND_HALT
- COMMAND
---

# Command: Halt (condition)

**Command: Halt**

- Cannot move.
- Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).

[Incapacitated](technical/incapacitated-status-group.md)

## Technical details

UID

`COMMAND_HALT`

[Stack ID](../core-rules/conditions.md): `COMMAND`

[Status groups](../core-rules/status-groups.md): [SG_Incapacitated](technical/incapacitated-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Paralyzed](technical/paralyzed-status-group.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 4

[More properties](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Sources of Command: Halt

- [Command: Halt](../spells/level-1/command-halt.md)
- [Command: Halt](../spells/level-1/command-halt-undead.md)
- [Mantle of Majesty: Halt](../features/actions/mantle-of-majesty-halt.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `COMMAND`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Command: Approach](command-approach-condition.md) | • Has to move toward the spellcaster using the shortest route possible.<br>• Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md). |
| Command: Halt | • Cannot move.<br>• Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md). |
