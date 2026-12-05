---
id: fearful-intimidating-presence
title_en: Fearful (Intimidating Presence)
section: conditions
source_url: https://bg3.wiki/wiki/Fearful_(Intimidating_Presence)
source_revision: 446700
source_lastmod: '2026-11-28T13:57:18Z'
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
- INTIMIDATING_PRESENCE
- FEARED
---

# Fearful (Intimidating Presence)

**Fearful**

- Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).
- Must run from the source of its fear and cannot take any additional actions.
- Targets can make a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear.

[Frightened](technical/frightened-status-group.md)

## Technical details

UID

`INTIMIDATING_PRESENCE`

[Stack ID](../core-rules/conditions.md): `FEARED`

[Status groups](../core-rules/status-groups.md): [SG_Frightened](technical/frightened-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Fleeing](technical/fleeing-status-group.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- Fearful creatures cannot make an attack of opportunity despite the game warning of it with a red arrow.

## Sources of Fearful

- [Intimidating Presence](../features/actions/intimidating-presence.md)
- [Maintain Intimidating Presence](../features/actions/maintain-intimidating-presence.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `FEARED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Command: Flee](command-flee-condition.md) | • Has to move as far away from the spellcaster by the fastest available means.<br>• Cannot take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md). |
| [Fearful](fearful.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).<br>• It must run from the source of its fear and cannot take any additional actions.<br>• Targets can make a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear. |
| Fearful | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).<br>• Must run from the source of its fear and cannot take any additional actions.<br>• Targets can make a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear. |
| [Fearful](fearful-eyebite.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md).<br>• It must run from the source of its fear and cannot take any additional actions.<br>• Targets can make a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect if they end their turn out of sight from their source of fear. |
| [Missing Pets](missing-pets-condition.md) | • Cannot move.<br>• Affected entities have [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md). |

## Brief preview

[Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Attack Rolls](../core-rules/attacks.md), and must run from the source of its fear and cannot take additional actions. Makes a [Saving Throw](../core-rules/saving-throws.md) to shake off this effect at the end of their turn.
