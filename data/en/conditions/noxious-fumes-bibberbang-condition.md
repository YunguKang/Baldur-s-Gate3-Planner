---
id: noxious-fumes-bibberbang-condition
title_en: Noxious Fumes (Bibberbang, condition)
section: conditions
source_url: https://bg3.wiki/wiki/Noxious_Fumes_(Bibberbang,_condition)
source_revision: 447185
source_lastmod: '2026-11-28T13:55:43Z'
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
- BIBBERBANG_FUMES
- POISONED
---

# Noxious Fumes (Bibberbang, condition)

> For the similar condition that deals [Acid](../core-rules/damage-types/acid.md) damage instead, see [Noxious Fumes](noxious-fumes-acid-condition.md)

**Noxious Fumes**

- Affected entity takes 1d4 [Poison](../core-rules/damage-types/poison.md) each turn. It must succeed a [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or take an additional 2d4 [Poison](../core-rules/damage-types/poison.md), taking half damage in a success.

[Poisoned](technical/poisoned-status-group.md)

## Technical details

UID

`BIBBERBANG_FUMES`

[Stack ID](../core-rules/conditions.md): `POISONED`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Sources of Noxious Fumes

- [Noxious Fumes](../core-rules/surfaces/noxious-fumes.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `POISONED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Assassin's Blood](assassins-blood-condition.md) | • Creature must succeed a Constitution [Saving Throw](../core-rules/saving-throws.md) or take 1d12 [Poison](../core-rules/damage-types/poison.md) and get Poisoned until the next Long Rest.<br>• On a successful save, it still takes half damage. |
| Noxious Fumes | • Affected entity takes 1d4 [Poison](../core-rules/damage-types/poison.md) each turn. It must succeed a [DC](../core-rules/dice-rolls.md) 15 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) or take an additional 2d4 [Poison](../core-rules/damage-types/poison.md), taking half damage in a success. |
| [Poisoned](poisoned.md) | • Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md). |
| [Poisonous Fumes](poisonous-fumes.md) | • Takes 1d4 [Poison](../core-rules/damage-types/poison.md) damage per turn.<br>• Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md). |
| [Sickly](sickly.md) | • Feeling extremely off - suspiciously so. |
