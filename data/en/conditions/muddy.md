---
id: muddy
title_en: Muddy
section: conditions
source_url: https://bg3.wiki/wiki/Muddy
source_revision: 447085
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
uids:
- MEPHIT_MUD_RESTRAINED
- MEPHIT_MUD_RESTRAINED
---

# Muddy

> Not to be confused with [Mud-Drenched (condition)](https://bg3.wiki/wiki/Mud-Drenched_(condition))

**Muddy**

- Affect entity is covered in hardened mud and its [Movement Speed](../core-rules/resources.md) is halved.
- [Attack Rolls](../core-rules/attacks.md) against it have [Advantage](../core-rules/advantage.md), while the entity's Attack Rolls and [Dexterity](../core-rules/abilities/dexterity.md) [Saving Throws](../core-rules/saving-throws.md) have [Disadvantage](../core-rules/advantage.md).
- [Immune](../core-rules/resistances.md) to [Burning](burning.md) and [Wild Magic: Burning](wild-magic-burning-condition.md).
- [Resistant](../core-rules/resistances.md) to [Fire](../core-rules/damage-types/fire.md) damage.

## Technical details

UID

`MEPHIT_MUD_RESTRAINED`

[Stack ID](../core-rules/conditions.md): `MEPHIT_MUD_RESTRAINED`

[Status groups](../core-rules/status-groups.md): [SG_Restrained](technical/restrained-status-group.md), [SG_Condition](technical/sg-condition.md)

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- Muddy creatures cannot make an Attack of Opportunity despite the game warning of it with the red arrow.
- [Wet](wet.md) does not remove or prevent Muddy.

## Sources of Muddy

- [Death Burst (Mud)](../features/actions/death-burst-mud.md)
- [Mud Breath](../features/actions/mud-breath.md)
- [Slam (Mud Elemental)](../features/actions/slam-mud-elemental.md)
