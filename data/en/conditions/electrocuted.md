---
id: electrocuted
title_en: Electrocuted
section: conditions
source_url: https://bg3.wiki/wiki/Electrocuted
source_revision: 442754
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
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
- SHOCKED_SURFACE
- SHOCKED
---

# Electrocuted

**Electrocuted**

- Takes 1d4 [Lightning](../core-rules/damage-types/lightning.md) damage at the start of each turn.

## Technical details

UID

`SHOCKED_SURFACE`

[Stack ID](../core-rules/conditions.md): `SHOCKED`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md)

## Sources of Electrocuted

- [Electrified Steam](../core-rules/surfaces/electrified-steam.md)
- [Electrified Water](../core-rules/surfaces/electrified-water.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SHOCKED`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Electrocuted | • Takes 1d4 [Lightning](../core-rules/damage-types/lightning.md) damage at the start of each turn. |
| [Shocked](shocked.md) | • Cannot take [Reactions](../core-rules/resources.md) and has [Disadvantage](../core-rules/advantage.md) on [Ability Checks](../core-rules/abilities.md) and [Saving Throws](../core-rules/saving-throws.md) using [Dexterity](../core-rules/abilities/dexterity.md). |
