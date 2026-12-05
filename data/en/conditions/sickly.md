---
id: sickly
title_en: Sickly
section: conditions
source_url: https://bg3.wiki/wiki/Sickly
source_revision: 445337
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Unobtainable
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- CAMP_DAISY_SICK
- POISONED
---

# Sickly

|  | This article is about content – such as characters, quests, items, or mechanics – that **does not appear in normal gameplay** as of Patch 8, but can still be accessed through third party tools. |
|---|---|

**Sickly**

- Feeling extremely off - suspiciously so.

[Poisoned](technical/poisoned-status-group.md)

## Technical details

UID

`CAMP_DAISY_SICK`

[Stack ID](../core-rules/conditions.md): `POISONED`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Condition](technical/sg-condition.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned)

## Notes

- There is a vestigial check for this condition in `CAMP_Wyll`, `CAMP_Astarion`, and `CAMP_Gale`
- Appears to be part of a cut progression with [Worn Out](worn-out.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `POISONED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Assassin's Blood](assassins-blood-condition.md) | • Creature must succeed a Constitution [Saving Throw](../core-rules/saving-throws.md) or take 1d12 [Poison](../core-rules/damage-types/poison.md) and get Poisoned until the next Long Rest.<br>• On a successful save, it still takes half damage. |
| [Noxious Fumes](noxious-fumes-bibberbang-condition.md) | • Affected entity takes 1d4 [Poison](../core-rules/damage-types/poison.md) each turn. It must succeed a [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or take an additional 2d4 [Poison](../core-rules/damage-types/poison.md), taking half damage in a success. |
| [Poisoned](poisoned.md) | • Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md). |
| [Poisonous Fumes](poisonous-fumes.md) | • Takes 1d4 [Poison](../core-rules/damage-types/poison.md) damage per turn.<br>• Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md). |
| Sickly | • Feeling extremely off - suspiciously so. |
