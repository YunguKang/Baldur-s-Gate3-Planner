---
id: smokepowder-barrel
title_en: Smokepowder Barrel
section: items/consumables
source_url: https://bg3.wiki/wiki/Smokepowder_Barrel
source_revision: 447411
source_lastmod: '2026-11-24T22:14:44Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Consumables
- Common items
- Sources of Force damage
- Sources of Fire damage
uids:
- CONT_Barrel_Smokepowder_A
- 9c875b66-4024-487f-b67c-0c175538eb5c
- OBJ_Barrel_Filled_Smokepowder
---

# Smokepowder Barrel

**Smokepowder Barrel** is a common [Consumable](consumables.md) that can be [thrown](../../features/actions/throw.md) and [explodes](explosives.md) if ignited. It creates a highly flammable surface when broken.

Given the volatility of its contents, this barrel ought to be opened carefully.

## Properties

- [Consumables](consumables.md)
- Single Use
- Rarity: Common
- Weight: 26 kg (52 lb)
- Price: 5 gp
- UID `CONT_Barrel_Smokepowder_A` UUID `9c875b66-4024-487f-b67c-0c175538eb5c` Stats `OBJ_Barrel_Filled_Smokepowder`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a barrel

- If broken, Creates area: [Smokepowder](../../core-rules/surfaces/smokepowder-surface.md)

## When ignited

[Explosion](../../features/actions/explosion-smokepowder-barrel.md)

The smokepowder inside explodes when ignited, damaging everything in the vicinity.

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- AoE: 6 m (20 ft) Radius
- Pushes: 6 m (20 ft)

## Area: Smokepowder

**[Smokepowder](../../core-rules/surfaces/smokepowder-surface.md)**AoE: 6 m (20 ft) Radius Explosive. Type: [Surface](../../core-rules/areas.md)

## Where to find

- In various locations throughout the game including:
  - **Act One**
    - Around 11 in the [Zhentarim Hideout](../../locations/zhentarim-basement.md)
    - 1 in the [Blacksmith's house](../../meta/blighted-village.md) cellar
    - 7 behind the [Zhentarims](../../lore/zhentarim.md) in the [Shattered Sanctum](../../locations/shattered-sanctum.md)
    - 2 behind [Dror Ragzlin](../../creatures/dror-ragzlin.md) in the [Shattered Sanctum](../../locations/shattered-sanctum.md)
  - **Act Three**
    - In [Felogyr's Fireworks](../../locations/felogyrs-fireworks.md)
    - On the tracks in front of the [Steel Watch Foundry](../../locations/steel-watch-foundry.md)

## Notes

- The barrel explodes if thrown or placed onto a fire surface. This also creates a smokepowder surface that also explodes, dealing:
  - 2d6 (2~12) [Fire](../../core-rules/damage-types/fire.md) damage ([DC](../../core-rules/dice-rolls.md) 12 [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throw](../../core-rules/saving-throws.md) to negate)
  - 2d6 (2~12) [Force](../../core-rules/damage-types/force.md) damage
- The saving throws against the explosion and smokepowder surface ignition share the same DC, but are independent rolls.
- Creatures on the outer edge of the blast radius may take no damage from the smokepowder igniting, but are knocked back and take explosion damage.
- The barrel does not explode if it is thrown well outside a fire surface, but the smokepowder ignites if its area overlaps the fire surface.
- If the barrel impacts sufficiently close to the thrower, it does not explode even if it lands directly on a fire surface, but the smokepowder still ignites.
