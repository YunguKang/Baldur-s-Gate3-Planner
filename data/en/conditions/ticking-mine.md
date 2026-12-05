---
id: ticking-mine
title_en: Ticking Mine
section: conditions
source_url: https://bg3.wiki/wiki/Ticking_Mine
source_revision: 445560
source_lastmod: '2026-11-28T13:57:15Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No status groups (temp)
- No stack type (temp)
- Conditions without sources
- Has tick type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- EXPLOSIVE_MINE_ORTHON
---

# Ticking Mine

**Ticking Mine**

- You can hear the faint ticking of a nearby trap...

## Technical details

[Stack ID](../core-rules/conditions.md): `EXPLOSIVE_MINE_ORTHON`

[Loses duration](../core-rules/conditions.md): start of round

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## Notes

- Applied to [Orthonic Handbomb](../items/consumables/orthonic-handbomb.md) when thrown. After the end of that round, this condition becomes [Quickly Ticking Mine](quickly-ticking-mine.md).

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `EXPLOSIVE_MINE_ORTHON`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Quickly Ticking Mine](quickly-ticking-mine.md) | • This grenade will explode on the end of its turn! |
| Ticking Mine | • You can hear the faint ticking of a nearby trap... |
