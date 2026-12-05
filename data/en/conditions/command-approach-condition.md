---
id: command-approach-condition
title_en: 'Command: Approach (condition)'
section: conditions
source_url: https://bg3.wiki/wiki/Command:_Approach_(condition)
source_revision: 446391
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
- COMMAND_APPROACH
- COMMAND
---

# Command: Approach (condition)

**Command: Approach**

- Has to move toward the spellcaster using the shortest route possible.
- Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).

## Technical details

UID

`COMMAND_APPROACH`

[Stack ID](../core-rules/conditions.md): `COMMAND`

[Status groups](../core-rules/status-groups.md): [SG_Approaching](technical/sg-approaching.md)

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 0

[More properties](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Command: Approach

- [Command: Approach](../spells/level-1/command-approach.md)
- [Command: Approach](../spells/level-1/command-approach-undead.md)
- [Mantle of Majesty: Approach](../features/actions/mantle-of-majesty-approach.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `COMMAND`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Command: Approach | • Has to move toward the spellcaster using the shortest route possible.<br>• Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md). |
| [Command: Halt](command-halt-condition.md) | • Cannot move.<br>• Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md). |
