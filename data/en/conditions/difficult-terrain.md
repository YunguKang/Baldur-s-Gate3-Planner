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

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_DifficultTerrain](technical/difficult-terrain-status-group.md)

[More properties](../core-rules/conditions.md): [DisableCombatlog](technical/status-properties-disablecombatlog.md), [DisableOverhead](technical/status-properties-disableoverhead.md)

## Notes

- Movement speed isn't actually halved, instead the movement speed cost is doubled when in difficult terrain. A creature must spend 2 m (7 ft) of movement to move 1 m (3 ft) through an area of **difficult terrain**.
  - Movement speed cost is doubled both for moving, and for actions like [Brace (Melee)](../features/actions/brace-melee.md), [Brace (Ranged)](../features/actions/brace-ranged.md) and [Prepare](../features/actions/prepare.md).
  - The movement speed cost will go back to normal as soon as you leave the surface.
- You can fly over Difficult Terrain.
- You can gain immunity to the effects of **Difficult Terrain** with the following: [Boots of Genial Striding](../equipment/footwear/boots-of-genial-striding.md), [Helldusk Boots](../equipment/footwear/helldusk-boots.md), [Ring of Free Action](../equipment/rings/ring-of-free-action.md), [Freedom of Movement](../spells/level-4/freedom-of-movement.md), [Land's Stride: Difficult Terrain](../features/passive/lands-stride-difficult-terrain.md), [Advanced Unarmoured Movement](../features/passive/advanced-unarmoured-movement.md), [Mobile: Evade Difficult Terrain](../features/passive/mobile-evade-difficult-terrain.md).
  - Note that a lot of surfaces also have other effects like [proning](prone.md), and you will **not** be immune to these

## Sources of Difficult Terrain

- [Black Tentacles](../core-rules/surfaces/black-tentacles.md)
- [Grease](../core-rules/surfaces/grease-surface.md)
- [Ice](../core-rules/surfaces/ice.md)
- [Sewage](../core-rules/surfaces/sewage.md)
- [Spikes](../core-rules/surfaces/spikes.md)
- [Void](../core-rules/surfaces/void.md)
- [Wall of Thorns](../spells/areas/wall-of-thorns-area.md)
- [Hunger of Hadar](hunger-of-hadar-aura.md)
- [Insect Plague](insect-plague-aura.md)
- [Rampart Aura](rampart-aura-condition.md)
- [Wild Magic: Vine Growth](wild-magic-vine-growth-condition.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `DIFFICULT_TERRAIN`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Difficult Terrain | • [Movement Speed](../core-rules/resources.md) halved |
| [Difficult Terrain: Deep Water](difficult-terrain-deep-water.md) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Lava](difficult-terrain-lava.md) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Mud](difficult-terrain-mud.md) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Vines](difficult-terrain-vines.md) | • [Movement speed](../core-rules/resources.md) halved. |
| [Difficult Terrain: Web](difficult-terrain-web.md) | • [Movement speed](../core-rules/resources.md) halved. |
| [Plant Growth](plant-growth-condition.md) | • The ground is covered with plants and weeds. [Movement Speed](../core-rules/resources.md) is quartered. |
