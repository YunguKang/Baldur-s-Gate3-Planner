---
id: smokepowder-satchel
title_en: Smokepowder Satchel
section: items/consumables
source_url: https://bg3.wiki/wiki/Smokepowder_Satchel
source_revision: 447424
source_lastmod: '2026-11-24T22:37:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Consumables
- Common items
- Sources of Force damage
uids:
- UNI_Bag_Blackpowder
- 08c75e58-6e70-469a-a22e-44c184995e6c
- OBJ_Bag_BlackPowder
---

# Smokepowder Satchel

**Smokepowder Satchel** is a [Consumable](consumables.md) that can be [thrown](../../features/actions/throw.md), [explodes](explosives.md) if ignited, and creates a highly flammable surface when broken.

This leather bag is packed tight with acrid-smelling black grains.

## Properties

- [Consumables](consumables.md)
- Single Use
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 90 gp
- UID `UNI_Bag_Blackpowder` UUID `08c75e58-6e70-469a-a22e-44c184995e6c` Stats `OBJ_Bag_BlackPowder`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a satchel

- If broken, Creates area: [Smokepowder](../../core-rules/surfaces/smokepowder-surface.md)

## When ignited

[Explosion](../../features/actions/explosion-smokepowder-satchel.md)

The smokepowder inside explodes when ignited, damaging everything in the vicinity.

Automatically [Critically Hits](../../core-rules/critical-hit.md) objects and environments.

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- AoE: 6 m (20 ft) Radius
- Pushes: 3 m (10 ft)

## Area: Smokepowder

**[Smokepowder](../../core-rules/surfaces/smokepowder-surface.md)**AoE: 6 m (20 ft) Radius Explosive. Type: [Surface](../../core-rules/areas.md)

## Where to find

- Carried by [Barcus Wroot](../../creatures/barcus-wroot.md)
- Inside a hidden room in [Grymforge](../../locations/grymforge.md) at X: -585 Y: 388
- Inside the "Heavy backpack" in the basement of the windmill, accessed by the wooden hatch in the [Blighted Village](../../meta/blighted-village.md)
- Unique - cannot be bought or crafted via [Alchemy](../../core-rules/alchemy.md)

## Notes

- The satchel explodes if thrown or placed onto a fire surface. This additionally creates a Smokepowder area which also explodes, dealing:
  - 2d6 (2~12) [Fire](../../core-rules/damage-types/fire.md) damage ([DC](../../core-rules/dice-rolls.md) 12 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to negate)
  - 2d6 (2~12) [Force](../../core-rules/damage-types/force.md) damage
- The saving throws against the explosion and smokepowder surface ignition share the same DC, but are independent rolls.
- Independent of Fire, Force damage alone ignites the smokepowder surface.
- Creatures on the outer edge of the blast radius may take no damage from the smokepowder igniting, but might still be knocked back and take explosion damage.
