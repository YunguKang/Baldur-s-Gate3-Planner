---
id: poisoned-spider-meat
title_en: Poisoned (Spider Meat)
section: conditions
source_url: https://bg3.wiki/wiki/Poisoned_(Spider_Meat)
source_revision: 447587
source_lastmod: '2026-11-28T13:57:04Z'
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
- SHA_SPIDERMEAT_POISONED
- POTION_OF_POISON
---

# Poisoned (Spider Meat)

> This article is about the condition granted by licking the [spider meat](../meta/spider-meat.md) in Act Two. For the generic poison condition, see [Poisoned](poisoned.md). For other uses, see [Poisoned (disambiguation)](../disambiguation/poisoned-disambiguation.md).

**Poisoned**

- Deals 3d6 [Poison](../core-rules/damage-types/poison.md) per turn
- Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md).
- At the beginning of the turn, makes a [DC](../core-rules/dice-rolls.md) 13 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) to end the condition on success.

[Poisoned](technical/poisoned-status-group.md)

## Technical details

UID

`SHA_SPIDERMEAT_POISONED`

[Stack ID](../core-rules/conditions.md): `POTION_OF_POISON`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Poisoned](https://bg3.wiki/wiki/SG_Poisoned), [SG_Condition](technical/sg-condition.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Sources of Poisoned

- [Spider meat](../meta/spider-meat.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `POTION_OF_POISON`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Poisoned | • Deals 3d6 [Poison](../core-rules/damage-types/poison.md) per turn<br>• Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md).<br>• At the beginning of the turn, makes a [DC](../core-rules/dice-rolls.md) 13 [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md) to end the condition on success. |
| [Poisoned](poisoned-suspicious-poison.md) | • Suffers [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md). |
