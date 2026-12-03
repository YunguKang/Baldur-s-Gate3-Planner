---
id: heat-metal-condition
title_en: Heat Metal (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Heat_Metal_(condition)
source_revision: 448939
source_lastmod: '2026-11-28T13:54:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No status groups (temp)
- No stack type (temp)
- No stack priority (temp)
- Has tick type
- Has status properties
- Conditions
uids:
- HEAT_METAL
- HEAT_METAL_3
- HEAT_METAL_4
- HEAT_METAL_5
- HEAT_METAL_6
---

# Heat Metal (condition)

**Heat Metal**

- Heats up a metal weapon or armour on a creature with no save (weapon is automatically prioritized).
- Metal weapons are dropped if the creature holding it fails their initial [Saving Throw](../core-rules/saving-throws.md).
- If the creature is touching the heated metal item, they receive [Disadvantage](../core-rules/advantage.md) on [Attack Rolls](../core-rules/attacks.md) and [Ability Checks](../core-rules/abilities.md).
- Each subsequent turn, if the creature is still touching the metal, the spellcaster can use [Heat Metal: Reapply Damage](../spells/level-2/heat-metal-reapply-damage.md) to deal another 2d8 [Fire](../core-rules/damage-types/fire.md) damage, forcing the creature to pass a Saving Throw again or drop the item (if it is a metal weapon).

## Technical details

UIDs

`HEAT_METAL`

`HEAT_METAL_3`

`HEAT_METAL_4`

`HEAT_METAL_5`

`HEAT_METAL_6`

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [RemoveOnLongRest](technical/status-properties-removeonlongrest.md), [TickingWithSource](technical/status-properties-tickingwithsource.md)

## Sources of Heat Metal

- [Heat Metal](../spells/level-2/heat-metal.md)
- [Rolan's Fireball](../spells/level-4/rolans-fireball.md)
