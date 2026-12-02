---
id: hideous-laughter
title_en: Hideous Laughter
section: conditions
source_url: https://bg3.wiki/wiki/Hideous_Laughter
source_revision: 446855
source_lastmod: '2026-11-28T13:54:16Z'
retrieved: '2026-12-01'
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
- HIDEOUS_LAUGHTER
---

# Hideous Laughter

**Hideous Laughter**

- Can't move or take [Actions](../core-rules/resources.md), [Bonus Actions](../core-rules/resources.md), or [Reactions](../core-rules/resources.md), and has [Disadvantage](../core-rules/advantage.md) on [Strength](../core-rules/abilities/strength.md) and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- At the end of its turn or when it takes damage, the entity can try to shake off the effect.

[Prone](technical/prone-status-group.md), [Unconscious](technical/unconscious-status-group.md)

## Technical details

UID

`HIDEOUS_LAUGHTER`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Prone](technical/prone-status-group.md), [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Unconscious](technical/unconscious-status-group.md)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- Hideous Laughter uses [Prone](prone.md) as a parent status, and as such inherits the following status groups: `SG_Prone, SG_Condition, SG_Unconscious`. [Legendary Resistance: Incapacitation](https://bg3.wiki/wiki/Legendary_Resistance:_Incapacitation), via the script `AppliesCrowdControlStatus()`, checks for `SG_Prone` and `SG_Unconscious` and as such correctly triggers on cast attempts for Hideous Laughter.
- Unlike ordinary prone, this condition cannot be cleared with the [Help](../features/actions/help.md) action.

## Sources of Hideous Laughter

- [Scroll of Tasha's Hideous Laughter](https://bg3.wiki/wiki/Scroll_of_Tasha's_Hideous_Laughter)
- [Grim Irony](../features/passive/grim-irony.md)
- [Tasha's Hideous Laughter](../spells/level-1/tashas-hideous-laughter.md)
