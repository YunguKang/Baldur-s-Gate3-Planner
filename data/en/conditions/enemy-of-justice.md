---
id: enemy-of-justice
title_en: Enemy of Justice
section: conditions
source_url: https://bg3.wiki/wiki/Enemy_of_Justice
source_revision: 442786
source_lastmod: '2026-11-28T13:54:49Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without sources
- No stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Bugs
- Conditions
uids:
- GB_GUARDKILLER
---

# Enemy of Justice

**Enemy of Justice**

- Wanted for killing a guard. Allied guards will attack on sight.

## Technical details

UID

`GB_GUARDKILLER`

[Loses duration](../core-rules/conditions.md): N/A

[More properties](../core-rules/conditions.md): [IgnoreResting](technical/status-properties-ignoreresting.md)

## Notes

- [Disguise Self](disguise-self-condition.md) prevents guards from attacking characters with this condition.
- This condition only upsets the faction whose guards you killed and clears when starting a new Act (Act One to Act Two or Act Two to Act Three).
- If a character is forced to kill a guard, for example by [Crown of Madness](../spells/level-2/crown-of-madness.md), they still receive this condition.
- This condition is removed upon death, even upon a subsequent [Revivify](../spells/level-3/revivify.md) or resurrection from [Withers](../creatures/withers.md).

## Bugs

- May permanently persist on a character in an Act where it was triggered despite no remaining "witness" guards.
