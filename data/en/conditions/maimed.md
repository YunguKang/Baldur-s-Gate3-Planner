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

- The affected creature's [Movement Speed](../core-rules/resources.md) is reduced to 0.
- The affected creature has [Disadvantage](../core-rules/advantage.md) on Dexterity [Saving Throws](../core-rules/saving-throws.md).
- The condition is removed by healing.

## Technical details

UID

`CRIPPLED`

[Stack ID](../core-rules/conditions.md): `CRIPPLED`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Condition](https://bg3.wiki/wiki/SG_Condition)

[Loses duration](../core-rules/conditions.md): end of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- This condition is known as `CRIPPLED` in the game files, but the display name is Maimed. It may have been renamed during development, as its localization string indicates "Maimed" is version 2 of that string.
- [Ring of Free Action](../equipment/rings/ring-of-free-action.md) grants immunity to maimed.

## Bugs

- This condition lacks a proper [Status Group](https://bg3.wiki/wiki/Status_groups), such as [SG_Restrained](technical/restrained-status-group.md), and thus can be applied to a creature that has [Freedom of Movement](freedom-of-movement-condition.md).

## Sources of Maimed

- [Aspect of the Beast: Wolverine](../features/passive/aspect-of-the-beast-wolverine.md)
- [Maiming Strike](../features/actions/maiming-strike.md)
- [Main Hand Attack (Steel Watcher)](https://bg3.wiki/wiki/Main_Hand_Attack_(Steel_Watcher))
- [Multiattack (Steel Watcher Titan)](https://bg3.wiki/wiki/Multiattack_(Steel_Watcher_Titan))
