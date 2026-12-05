---
id: malefic-possession
title_en: Malefic Possession
section: conditions
source_url: https://bg3.wiki/wiki/Malefic_Possession
source_revision: 447032
source_lastmod: '2026-11-28T13:55:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- Has status groups
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_GHOST_POSSESSED
- LOW_OSKARSBELOVED_AURA
---

# Malefic Possession

**Malefic Possession**

- The affected entity acts according to the [Possessing](../spells/level-5/possession.md) ghost's will and takes 4d8 [Necrotic](../core-rules/damage-types/necrotic.md) damage each turn until it dies or is [Turned](turned.md).

## Technical details

UID

`LOW_GHOST_POSSESSED`

[Stack ID](../core-rules/conditions.md): `LOW_OSKARSBELOVED_AURA`

[Status groups](../core-rules/status-groups.md): [SG_Possessed](https://bg3.wiki/wiki/SG_Possessed)

[Loses duration](../core-rules/conditions.md): start of turn

[Stack priority](../core-rules/conditions.md): 8

[More properties](../core-rules/conditions.md): [ForceOverhead](technical/status-properties-forceoverhead.md), [LoseControl](technical/status-properties-losecontrol.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## Notes

- An affected party member is fully controlled by the game's AI, which may behave in unexpected ways.

## Sources of Malefic Possession

- [Possession](../spells/level-5/possession.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `LOW_OSKARSBELOVED_AURA`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Harrowed](harrowed.md) | • The affected entity is psychically oppressed by a powerful ghost. It has [Disadvantage](../core-rules/advantage.md) on Charisma and Wisdom [Saving Throws](../core-rules/saving-throws.md). |
| Malefic Possession | • The affected entity acts according to the [Possessing](../spells/level-5/possession.md) ghost's will and takes 4d8 [Necrotic](../core-rules/damage-types/necrotic.md) damage each turn until it dies or is [Turned](turned.md). |
