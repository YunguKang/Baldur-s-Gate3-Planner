---
id: difficult-terrain
title_en: Difficult Terrain
section: conditions
source_url: https://bg3.wiki/wiki/Difficult_Terrain
source_revision: 442637
source_lastmod: '2026-11-28T13:54:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Conditions without UIDs
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- DIFFICULT_TERRAIN
---

# Difficult Terrain

**Difficult Terrain**

- [Movement Speed](../core-rules/resources.md) halved

## Technical details

[Stack ID](../core-rules/conditions.md): `DIFFICULT_TERRAIN`

[Status groups](https://bg3.wiki/wiki/Status_groups): [SG_Surface](https://bg3.wiki/wiki/SG_Surface), [SG_DifficultTerrain](technical/difficult-terrain-status-group.md)

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## Notes

- Movement speed isn't actually halved, instead the movement speed cost is doubled when in difficult terrain. A creature must spend 2 m (7 ft) of movement to move 1 m (3 ft) through an area of **difficult terrain**.
  - Movement speed cost is doubled both for moving, and for actions like [Brace (Melee)](../features/actions/brace-melee.md), [Brace (Ranged)](../features/actions/brace-ranged.md) and [Prepare](../features/actions/prepare.md).
  - The movement speed cost will go back to normal as soon as you leave the surface.
- You can fly over Difficult Terrain.
- You can gain immunity to the effects of **Difficult Terrain** with the following: [Boots of Genial Striding](../equipment/footwear/boots-of-genial-striding.md), [Helldusk Boots](../equipment/footwear/helldusk-boots.md), [Ring of Free Action](../equipment/rings/ring-of-free-action.md), [Freedom of Movement](../spells/level-4/freedom-of-movement.md), [Land's Stride: Difficult Terrain](../features/passive/lands-stride-difficult-terrain.md), [Advanced Unarmoured Movement](../features/passive/advanced-unarmoured-movement.md), [Mobile: Evade Difficult Terrain](../features/passive/mobile-evade-difficult-terrain.md).
  - Note that a lot of surfaces also have other effects like [proning](prone.md), and you will **not** be immune to these

## Sources of Difficult Terrain

- [Black Tentacles](https://bg3.wiki/wiki/Black_Tentacles)
- [Grease](../core-rules/surfaces/grease-surface.md)
- [Ice](../core-rules/surfaces/ice.md)
- [Sewage](https://bg3.wiki/wiki/Sewage)
- [Spikes](https://bg3.wiki/wiki/Spikes)
- [Void](https://bg3.wiki/wiki/Void)
- [Wall of Thorns](https://bg3.wiki/wiki/Wall_of_Thorns_(area))
- [Hunger of Hadar](https://bg3.wiki/wiki/Hunger_of_Hadar_(aura))
- [Insect Plague](https://bg3.wiki/wiki/Insect_Plague_(aura))
- [Rampart Aura](https://bg3.wiki/wiki/Rampart_Aura_(condition))
- [Wild Magic: Vine Growth](https://bg3.wiki/wiki/Wild_Magic:_Vine_Growth_(condition))

## Conditions with the same stack ID

Conditions with the

stack ID

DIFFICULT_TERRAIN

, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Difficult Terrain | • [Movement Speed](../core-rules/resources.md) halved |
| [Difficult Terrain: Deep Water](https://bg3.wiki/wiki/Difficult_Terrain:_Deep_Water) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Lava](https://bg3.wiki/wiki/Difficult_Terrain:_Lava) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Mud](https://bg3.wiki/wiki/Difficult_Terrain:_Mud) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Vines](difficult-terrain-vines.md) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Web](https://bg3.wiki/wiki/Difficult_Terrain:_Web) | • [Movement speed](../core-rules/resources.md) halved. |
| [Plant Growth](https://bg3.wiki/wiki/Plant_Growth_(condition)) | • The ground is covered with plants and weeds. [Movement Speed](../core-rules/resources.md) is quartered. |
