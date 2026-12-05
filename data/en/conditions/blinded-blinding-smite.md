---
id: blinded-blinding-smite
title_en: Blinded (Blinding Smite)
section: conditions
source_url: https://bg3.wiki/wiki/Blinded_(Blinding_Smite)
source_revision: 446291
source_lastmod: '2026-11-28T13:57:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BLINDING_SMITE_BLINDED
- BLINDED
---

# Blinded (Blinding Smite)

> See also [Blinded](blinded.md)

**Blinded**

- The affected creature has [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md).
- Ranged attacks and spells of the affected creature have a range of 3 m (10 ft).
- Attack Rolls against affected creatures have [Advantage](../core-rules/advantage.md).
- At the end of each turn, the affected creature makes a [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md). If successful, the condition is removed.

[Blinded](technical/blinded-status-group.md)

## Technical details

UID

`BLINDING_SMITE_BLINDED`

[Stack ID](../core-rules/conditions.md): `BLINDED`

[Status groups](../core-rules/status-groups.md): [SG_Blinded](technical/blinded-status-group.md), [SG_Condition](technical/sg-condition.md)

[More properties](../core-rules/conditions.md): [Blind](technical/status-properties-blind.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- Being Blinded has no effect on the range of [Throw](../features/actions/throw.md) or any other action with the [IgnoreVisionBlock](../spells/technical/ignorevisionblock-spell-flag.md) flag.

## Sources of Blinded

- [Blinding Smite](../spells/level-3/blinding-smite.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BLINDED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Blinded | • The affected creature has [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md).<br>• Ranged attacks and spells of the affected creature have a range of 3 m (10 ft).<br>• Attack Rolls against affected creatures have [Advantage](../core-rules/advantage.md).<br>• At the end of each turn, the affected creature makes a [Constitution](../core-rules/abilities/constitution.md) [Saving Throw](../core-rules/saving-throws.md). If successful, the condition is removed. |
| [Blinded](blinded-sunbeam.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).<br>• Attack Rolls against Blinded creatures have [Advantage](../core-rules/advantage.md). |
| [Blinded](blinded.md) | • Has [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).<br>• Attack Rolls against Blinded creatures have [Advantage](../core-rules/advantage.md). |
