---
id: assassins-blood-condition
title_en: Assassin's Blood (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Assassin's_Blood_(condition)
source_revision: 446210
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Conditions without sources
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- POISON_ASSASSINS_BLOOD
- POISONED
---

# Assassin's Blood (condition)

**Assassin's Blood**

- Creature must succeed a Constitution [Saving Throw](../core-rules/saving-throws.md) or take 1d12 [Poison](../core-rules/damage-types/poison.md) and get Poisoned until the next Long Rest.
- On a successful save, it still takes half damage.

[Poisoned](technical/poisoned-status-group.md)

## Technical details

UID

`POISON_ASSASSINS_BLOOD`

[Stack ID](../core-rules/conditions.md): `POISONED`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- The description does not match the condition's effects. The condition instead applies Disadvantage on all ability checks and attack rolls.
- Currently, the only way to obtain this condition is through a 1 in 100 chance after kissing [Minthara](../creatures/minthara.md), and then randomly obtaining this poison amongst a list of other poisons.

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `POISONED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Assassin's Blood | • Creature must succeed a Constitution [Saving Throw](../core-rules/saving-throws.md) or take 1d12 [Poison](../core-rules/damage-types/poison.md) and get Poisoned until the next Long Rest.<br>• On a successful save, it still takes half damage. |
| [Noxious Fumes](noxious-fumes-bibberbang-condition.md) | • Affected entity takes 1d4 [Poison](../core-rules/damage-types/poison.md) each turn. It must succeed a [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or take an additional 2d4 [Poison](../core-rules/damage-types/poison.md), taking half damage in a success. |
| [Poisoned](poisoned.md) | • Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md). |
| [Poisonous Fumes](poisonous-fumes.md) | • Takes 1d4 [Poison](../core-rules/damage-types/poison.md) damage per turn.<br>• Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md). |
| [Sickly](sickly.md) | • Feeling extremely off - suspiciously so. |
