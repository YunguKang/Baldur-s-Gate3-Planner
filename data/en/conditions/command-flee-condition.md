---
id: command-flee-condition
title_en: 'Command: Flee (condition)'
section: conditions
source_url: https://bg3.wiki/wiki/Command:_Flee_(condition)
source_revision: 446392
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- COMMAND_FLEE
- FEARED
---

# Command: Flee (condition)

**Command: Flee**

- Has to move as far away from the spellcaster by the fastest available means.
- Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md).

## Technical details

UID

`COMMAND_FLEE`

[Stack ID](../core-rules/conditions.md): `FEARED`

[Status groups](../core-rules/status-groups.md): [SG_Condition](technical/sg-condition.md), [SG_Fleeing](technical/fleeing-status-group.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Sources of Command: Flee

- [Command: Flee](../spells/level-1/command-flee.md)
- [Command: Flee (Undead)](../spells/level-1/command-flee-undead.md)
- [Mantle of Majesty: Flee](../features/actions/mantle-of-majesty-flee.md)
- [Psionic Suggestion: Flee](../spells/level-1/psionic-suggestion-flee.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `FEARED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Command: Flee | • Has to move as far away from the spellcaster by the fastest available means.<br>• Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md). |
| [Fearful](fearful.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).<br>• It must run from the source of its fear and cannot take any additional actions.<br>• Targets can make a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear. |
| [Fearful](fearful-intimidating-presence.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).<br>• Must run from the source of its fear and cannot take any additional actions.<br>• Targets can make a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear. |
| [Fearful](fearful-eyebite.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).<br>• It must run from the source of its fear and cannot take any additional actions.<br>• Targets can make a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear. |
| [Missing Pets](missing-pets-condition.md) | • Cannot move.<br>• Affected entities have [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md). |
