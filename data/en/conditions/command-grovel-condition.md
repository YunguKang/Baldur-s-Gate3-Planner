---
id: command-grovel-condition
title_en: 'Command: Grovel (condition)'
section: conditions
source_url: https://bg3.wiki/wiki/Command:_Grovel_(condition)
source_revision: 446393
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions
uids:
- COMMAND_GROVEL
---

# Command: Grovel (condition)

**Command: Grovel**

- Can't move or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md), and has [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- Attacks against a grovelling creature have [Advantage](../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.

[Prone](technical/prone-status-group.md), [Unconscious](technical/unconscious-status-group.md)

## Technical details

UID

`COMMAND_GROVEL`

[Status groups](../core-rules/status-groups.md): [SG_Prone](technical/prone-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Unconscious](technical/unconscious-status-group.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- Unlike [Prone](prone.md), a creature afflicted by **Command: Grovel** cannot spend half its movement speed to stand up. It will be completely disabled until the status effect expires at the end of its turn.

## Sources of Command: Grovel

- [Command: Grovel](../spells/level-1/command-grovel.md)
- [Command: Grovel (Undead)](../spells/level-1/command-grovel-undead.md)
- [Mantle of Majesty: Grovel](../features/actions/mantle-of-majesty-grovel.md)
- [Psionic Suggestion: Grovel](../spells/level-1/psionic-suggestion-grovel.md)
- [Psionic Suggestion: Halt](../spells/level-1/psionic-suggestion-halt.md)
