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

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- At the end of its turn or when it takes damage, the entity can try to shake off the effect.

[Prone](https://bg3.wiki/wiki/Prone_(status_group)), [Unconscious](https://bg3.wiki/wiki/Unconscious_(status_group))

## Technical details

UID

`HIDEOUS_LAUGHTER`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Prone](https://bg3.wiki/wiki/SG_Prone), [SG_Condition](https://bg3.wiki/wiki/SG_Condition), [SG_Unconscious](https://bg3.wiki/wiki/SG_Unconscious)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[More properties](https://bg3.wiki/wiki/Status_properties): [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Notes

- Hideous Laughter uses [Prone](https://bg3.wiki/wiki/Prone) as a parent status, and as such inherits the following status groups: `SG_Prone, SG_Condition, SG_Unconscious`. [Legendary Resistance: Incapacitation](https://bg3.wiki/wiki/Legendary_Resistance:_Incapacitation), via the script `AppliesCrowdControlStatus()`, checks for `SG_Prone` and `SG_Unconscious` and as such correctly triggers on cast attempts for Hideous Laughter.
- Unlike ordinary prone, this condition cannot be cleared with the [Help](https://bg3.wiki/wiki/Help) action.

## Sources of Hideous Laughter

- [Scroll of Tasha's Hideous Laughter](https://bg3.wiki/wiki/Scroll_of_Tasha%27s_Hideous_Laughter)
- [Grim Irony](https://bg3.wiki/wiki/Grim_Irony)
- [Tasha's Hideous Laughter](https://bg3.wiki/wiki/Tasha%27s_Hideous_Laughter)
