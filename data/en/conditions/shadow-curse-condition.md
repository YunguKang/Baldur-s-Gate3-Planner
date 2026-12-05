---
id: shadow-curse-condition
title_en: Shadow Curse (condition)
section: conditions
source_url: https://bg3.wiki/wiki/Shadow_Curse_(condition)
source_revision: 447809
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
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
- SCL_SHADOW_CURSE
- SCL_SHADOW_CURSE_1
- SCL_SHADOW_CURSE_2
- SCL_SHADOW_CURSE_3
- SCL_SAFE
---

# Shadow Curse (condition)

> See also: [Shadow Curse](../lore/shadow-curse.md)

**Shadow Curse**

- Without a light source, you will take 2d4 [Necrotic](../core-rules/damage-types/necrotic.md) damage every turn. This damage **doubles** each turn the party members are affected by the Shadow Curse.

## Technical details

UIDs

`SCL_SHADOW_CURSE`

`SCL_SHADOW_CURSE_1`

`SCL_SHADOW_CURSE_2`

`SCL_SHADOW_CURSE_3`

[Stack ID](../core-rules/conditions.md): `SCL_SAFE`

[Loses duration](../core-rules/conditions.md): end of turn

[Stack priority](../core-rules/conditions.md): 1

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [IgnoreResting](technical/status-properties-ignoreresting.md)

## Condition: Umbral Influx

**[Umbral Influx](umbral-influx.md)**

Duration: 1 turn

- Tendrils of shadow engulf the corpse, until it becomes unclear where the body ends and the shadows begin.

## Notes

- When a member of the party is affected by the Shadow Curse, the game automatically enters Turn-Based Mode.
- Damage from the Shadow Curse caps out at 16d4 (16~64) [Necrotic](../core-rules/damage-types/necrotic.md) per turn.
- NPCs and enemies that are not already undead receive the condition [Umbral Influx](umbral-influx.md) when killed, then revive with half their HP and the [Shadow-Cursed Undead](shadow-cursed-undead-condition.md) condition if killed without protection from it.
- Effective means of avoiding the Shadow Curse include:
  - Lit [Torches](../equipment/weapons/torch.md), nearby braziers, and other environmental light sources
  - Spells that emit light, such as [Light](../spells/level-0/light.md), [Dancing Lights](../spells/level-0/dancing-lights.md), [Produce Flame](../spells/level-0/produce-flame.md), or [Daylight](../spells/level-3/daylight.md)
  - Pieces of magical equipment that naturally emit light, such as [The Blood of Lathander](../equipment/weapons/the-blood-of-lathander.md)
  - [Blessing of Selûne](blessing-of-selune.md)
  - [Pixie Blessing](pixie-blessing.md)
  - A [Moonlantern](../equipment/weapons/moonlantern.md) or [Shadow Lantern](../equipment/weapons/shadow-lantern.md) carried in the active weapon set or placed on the ground nearby.
  - Using [Remove Curse](../spells/level-3/remove-curse.md) to remove the condition. However, leaving and re-entering an affected area re-applies the condition.[1]
- Within deeper pockets of the Shadow Curse, such as the area surrounding the [Reithwin Town](../locations/reithwin-town.md) waypoint, weaker light sources may be immediately snuffed out. In these areas, *only* a [Pixie Blessing](pixie-blessing.md), Moonlantern or Shadow Lantern prevents the Shadow Curse from affecting the party.
- Enduring the Shadow Curse for two consecutive rounds without dying awards [Inspiration](../core-rules/inspiration.md) to a character with the [Outlander](../backgrounds/outlander.md) background.

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `SCL_SAFE`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| [Moonshield](moonshield.md) | • Protected by the light of a [Moonlantern](../equipment/weapons/moonlantern.md) or [Shadow Lantern](../equipment/weapons/shadow-lantern.md). The Shadow Curse does not affect this entity. |
| [Pixie Blessing](pixie-blessing.md) | • The Shadow Curse cannot affect this creature thanks to a pixie's protective magic. |
| Shadow Curse | • Without a light source, you will take 2d4 [Necrotic](../core-rules/damage-types/necrotic.md) damage every turn. This damage **doubles** each turn the party members are affected by the Shadow Curse. |

## References

1. ↑ [Video evidence](https://www.youtube.com/watch?v=hTZFVH5-2Hxw&t=75) using Patch #8 with no mods
