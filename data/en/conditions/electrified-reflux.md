---
id: electrified-reflux
title_en: Electrified Reflux
section: conditions
source_url: https://bg3.wiki/wiki/Electrified_Reflux
source_revision: 442752
source_lastmod: '2026-11-28T13:56:00Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- Conditions without sources
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- TWN_DISTILLERY_UNLOCK_LIGHTNING
- TWN_DISTILLERY_ELEM_STATUS
---

# Electrified Reflux

**Electrified Reflux**

- Lightning damage has charged Thisobald's special brew, letting him use [Electrified Regurgitation](../features/actions/electrified-regurgitation.md).

## Technical details

UID

`TWN_DISTILLERY_UNLOCK_LIGHTNING`

[Stack ID](../core-rules/conditions.md): `TWN_DISTILLERY_ELEM_STATUS`

[Stack priority](../core-rules/conditions.md): 2

[More properties](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md)

## Grants:

- **[Electrified Regurgitation](../features/actions/electrified-regurgitation.md) (Action)**: A sip from the Brewer's special booze causes him to vomit an electrified fluid that can [Stun](stunned.md) those it hits. (Recharge: Per turn.)

## Notes

- [Thunder](../core-rules/damage-types/thunder.md) damage also triggers this condition.

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `TWN_DISTILLERY_ELEM_STATUS`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Acid Reflux](acid-reflux.md) | • Acid damage has spoiled Thisobald's special brew, letting him use [Acidic Regurgitation](../features/actions/acidic-regurgitation.md). |
| [Burning Reflux](burning-reflux.md) | • Fire damage has ignited Thisobald's special brew, letting him use [Fiery Regurgitation](../features/actions/fiery-regurgitation.md). |
| [Cold Reflux](cold-reflux.md) | • Cold damage has chilled Thisobald's special brew, letting him use [Icy Regurgitation](../features/actions/icy-regurgitation.md). |
| Electrified Reflux | • Lightning damage has charged Thisobald's special brew, letting him use [Electrified Regurgitation](../features/actions/electrified-regurgitation.md). |
| [Gaseous Reflux](gaseous-reflux.md) | • Physical attacks have added gas to Thisobald's special brew, letting him use [Roaring Belch](../features/actions/roaring-belch.md). |
| [Rotten Reflux](rotten-reflux.md) | • Necrotic damage has spoiled Thisobald's special brew, letting him use [Rotting Regurgitation](../features/actions/rotting-regurgitation.md). |
| [Toxic Reflux](toxic-reflux.md) | • Poison damage has contaminated Thisobald's special brew, letting him use [Venomous Regurgitation](../features/actions/venomous-regurgitation.md). |
