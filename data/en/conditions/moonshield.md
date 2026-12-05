---
id: moonshield
title_en: Moonshield
section: conditions
source_url: https://bg3.wiki/wiki/Moonshield
source_revision: 447083
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- Has stack type
- Has stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- SCL_MOONSHIELD
- SCL_SAFE
---

# Moonshield

**Moonshield**

- Protected by the light of a [Moonlantern](../equipment/weapons/moonlantern.md) or [Shadow Lantern](../equipment/weapons/shadow-lantern.md). The [Shadow Curse](shadow-curse-condition.md) does not affect this entity.

## Technical details

UID

`SCL_MOONSHIELD`

[Stack ID](../core-rules/conditions.md): `SCL_SAFE`

[If already applied](../core-rules/conditions.md): do not apply

[Stack priority](../core-rules/conditions.md): 10

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## Notes

- Identical in effect to the [Pixie Blessing](pixie-blessing.md).

## Sources of Moonshield

- [Moonlantern](../equipment/weapons/moonlantern.md)
- [Shadow Lantern](../equipment/weapons/shadow-lantern.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SCL_SAFE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Moonshield | • Protected by the light of a [Moonlantern](../equipment/weapons/moonlantern.md) or [Shadow Lantern](../equipment/weapons/shadow-lantern.md). The [Shadow Curse](shadow-curse-condition.md) does not affect this entity. |
| [Pixie Blessing](pixie-blessing.md) | • The [Shadow Curse](shadow-curse-condition.md) cannot affect this creature thanks to a pixie's protective magic. |
| [Shadow Curse](shadow-curse-condition.md) | • Without a light source, you will take 2d4 [Necrotic](../core-rules/damage-types/necrotic.md) damage every turn. This damage **doubles** each turn the party members are affected by the Shadow Curse. |
