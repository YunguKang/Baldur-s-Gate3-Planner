---
id: maimed
title_en: Maimed
section: conditions
source_url: https://bg3.wiki/wiki/Maimed
source_revision: 443966
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Bugs
- Conditions
uids:
- CRIPPLED
- CRIPPLED
---

# Maimed

**Maimed**

- The affected creature's [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) is reduced to 0.
- The affected creature has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Dexterity [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- The condition is removed by healing.

## Technical details

UID

`CRIPPLED`

[Stack ID](https://bg3.wiki/wiki/Stack_ID): `CRIPPLED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Condition](https://bg3.wiki/wiki/SG_Condition)

[Loses duration](https://bg3.wiki/wiki/Conditions#Duration): end of turn

[More properties](https://bg3.wiki/wiki/Status_properties): [InitiateCombat](https://bg3.wiki/wiki/Status_properties/InitiateCombat)

## Notes

- This condition is known as `CRIPPLED` in the game files, but the display name is Maimed. It may have been renamed during development, as its localization string indicates "Maimed" is version 2 of that string.
- [Ring of Free Action](https://bg3.wiki/wiki/Ring_of_Free_Action) grants immunity to maimed.

## Bugs

- This condition lacks a proper [Status Group](https://bg3.wiki/wiki/Status_groups), such as [SG_Restrained](https://bg3.wiki/wiki/SG_Restrained), and thus can be applied to a creature that has [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement_(condition)).

## Sources of Maimed

- [Aspect of the Beast: Wolverine](https://bg3.wiki/wiki/Aspect_of_the_Beast:_Wolverine)
- [Maiming Strike](https://bg3.wiki/wiki/Maiming_Strike)
- [Main Hand Attack (Steel Watcher)](https://bg3.wiki/wiki/Main_Hand_Attack_(Steel_Watcher))
- [Multiattack (Steel Watcher Titan)](https://bg3.wiki/wiki/Multiattack_(Steel_Watcher_Titan))
