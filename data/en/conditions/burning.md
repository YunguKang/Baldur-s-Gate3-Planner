---
id: burning
title_en: Burning
section: conditions
source_url: https://bg3.wiki/wiki/Burning
source_revision: 446484
source_lastmod: '2026-11-28T13:54:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- Has status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- BURNING
- BURNING
---

# Burning

> Not to be confused with [Infernal Burning](infernal-burning.md) and [Burning (Orthonic)](burning-orthonic.md)

**Burning**

- Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn.

## Technical details

UID

`BURNING`

[Stack ID](../core-rules/conditions.md): `BURNING`

[Status groups](../core-rules/status-groups.md): [SG_Surface](technical/sg-surface.md), [SG_Light](technical/sg-light.md)

[Loses duration](../core-rules/conditions.md): start of turn

[More properties](../core-rules/conditions.md): [Burning](technical/status-properties-burning.md), [DisableOverhead](technical/status-properties-disableoverhead.md), [IgnoreResting](technical/status-properties-ignoreresting.md), [InitiateCombat](technical/status-properties-initiatecombat.md)

## Notes

- This condition can be removed with the [Help](../features/actions/help.md) action, using a [Healing Potion](../items/consumables/potion-of-healing.md), or by becoming [Wet](wet.md). Wet also grants immunity to Burning.
- The [Dip](../features/actions/dip.md) action can be used on Burning characters or objects to give weapons [Dipped in Fire](dipped-in-fire.md) for 3 turns.
- Both Burning and [Melting](melting.md) share the same Stack ID, so one prevents the application of the other until the original condition has timed out. As a result, a character that is affected by Burning can not be affected by Melting and may walk around freely in lava while only receiving 1d4 [Fire](../core-rules/damage-types/fire.md) damage instead of 10d6 [Fire](../core-rules/damage-types/fire.md) damage.
- Burning creatures take double damage from a [Fire Elemental's](../creatures/fire-elemental.md) [Multiattack](../features/actions/multiattack-fire-elemental.md), and are made [Brittle](brittle.md) by a [Water Elemental's](../creatures/water-elemental.md) [Winter's Breath](../features/actions/winters-breath.md).
- Burning creatures take an additional 1d4 [Weapon](../equipment/weapons/weapons.md) damage when attacked by the [Dragon's Grasp](../equipment/weapons/dragons-grasp.md) or [Firestoker](../equipment/weapons/firestoker.md).

## Sources of Burning

- [Fire](../core-rules/surfaces/fire-surface.md)
- [Wall of Fire](../spells/areas/wall-of-fire-area.md)
- [Alchemist's Fire](../items/consumables/alchemists-fire.md)
- [Arrow of Fire](../items/consumables/arrow-of-fire.md)
- [Cindermoth Cloak](../equipment/cloaks/cindermoth-cloak.md)
- [Blazing Hide](../features/passive/blazing-hide.md)
- [Cauteriser](../features/passive/cauteriser.md)
- [Elements of an Epoch](../features/passive/elements-of-an-epoch.md)
- [Fiery Return](../features/passive/fiery-return.md)
- [Flaming Shroud](../features/passive/flaming-shroud.md)
- [Hellstalker](../features/passive/hellstalker.md)
- [Hot Little Hands](../features/passive/hot-little-hands.md)
- [Legendary Action: Draconic Fury](../features/passive/legendary-action-draconic-fury.md)
- [Nature's Vengeance](../features/passive/natures-vengeance.md)
- [Unfettered Fire](../features/passive/unfettered-fire.md)
- [Alchemist's Fire (action)](../features/actions/alchemists-fire-action.md)
- [Burning Overflow](../features/actions/burning-overflow.md)
- [Fire Breath (Dragons)](../features/actions/fire-breath-dragons.md)
- [Flammable Slime Bomb (action)](../features/actions/flammable-slime-bomb-action.md)
- [Igniting Spark](../spells/level-4/igniting-spark.md)
- [Multiattack (Red Dragon)](../features/actions/multiattack-red-dragon.md)
- [Smouldering Touch](../features/actions/smouldering-touch.md)
- [Recast Dazzling Ray](../features/actions/recast-dazzling-ray.md)
- [Scorching Strike](../features/actions/scorching-strike.md)
- [Searing Blood](../features/actions/searing-blood.md)

## Creatures with Burning

- [Standing Torch](../world/standing-torch.md)

## Conditions with the same stack ID

Conditions with the [stack ID](../core-rules/conditions.md) `BURNING`, only one of these can be applied at the same time:

| Condition | Effects |
|---|---|
| Burning | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Burning](burning-orthonic.md) | • Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Burning Fiercely](burning-fiercely.md) | • Takes 1d10 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Holy Fire](holy-fire-condition.md) | • Takes 1~4 [Radiant](../core-rules/damage-types/radiant.md) damage per turn. |
| [Melting](melting.md) | • Takes 10d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Roiling Hellfire](roiling-hellfire.md) | • Flames from the heart of Avernus engulf this entity, inflicting 6d6 [Fire](../core-rules/damage-types/fire.md) damage per turn. |
| [Scorching Aura](scorching-aura.md) | • Attacks dealt by this entity deal a bonus 1d6 [Fire](../core-rules/damage-types/fire.md) damage unless it is made [Wet](wet.md). |

## Brief preview

Takes 1d4 [Fire](../core-rules/damage-types/fire.md) damage per turn. Can be removed via [Help](../features/actions/help.md), a [Healing Potion](../items/consumables/potion-of-healing.md), or by becoming [Wet](wet.md).
