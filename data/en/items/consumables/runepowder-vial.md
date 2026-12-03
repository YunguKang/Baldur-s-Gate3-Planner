---
id: runepowder-vial
title_en: Runepowder Vial
section: items/consumables
source_url: https://bg3.wiki/wiki/Runepowder_Vial
source_revision: 447421
source_lastmod: '2026-11-24T22:33:30Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Consumables
- Rare items
- Sources of Force damage
uids:
- UNI_UND_Runepowder_Vial
- 9220d896-4ff3-430f-9523-00d2a4dfbc17
- UND_OBJ_Runepowder_Vial
---

# Runepowder Vial

> Not to be confused with [Runepowder Barrel](runepowder-barrel.md) and [Runepowder Bomb](runepowder-bomb.md)

Runepowder Vial is a rare [Consumable](consumables.md). It can be [thrown](../../features/actions/throw.md) and [explodes](explosives.md) when broken.

[Runepowder](runepowder.md) was said to be invented by [Gaerdal Ironhand](https://forgottenrealms.fandom.com/wiki/Gaerdal_Ironhand), the protector god of [gnomes](../../races/gnome.md). A mere 23 vials were needed to repel an assault led by [Kurtulmak](https://forgottenrealms.fandom.com/wiki/Kurtulmak) and his [Kobold](../../races/kobold.md) Delvers.

## Properties

- [Consumables](consumables.md)
- Single Use
- Rarity: Rare
- Weight: 0.2 kg (0.4 lb)
- Price: 50 gp
- UID `UNI_UND_Runepowder_Vial` UUID `9220d896-4ff3-430f-9523-00d2a4dfbc17` Stats `UND_OBJ_Runepowder_Vial`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) the vial

- If broken, the vial explodes

## When ignited

[Runepowder Vial Explosion](../../features/actions/runepowder-vial-explosion.md)

The runepowder inside explodes when ignited, damaging everything in the vicinity.

Automatically [Critically Hits](../../core-rules/critical-hit.md) objects and environments.

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- AoE: 18 m (60 ft) Radius
- Pushes: 6 m (20 ft)

## Where to find

- Given by [Philomeen](../../creatures/philomeen.md) in [Grymforge](../../locations/grymforge.md) during quest [Find the Explosives](https://bg3.wiki/wiki/Find_the_Explosives)
- Unique - cannot be bought or crafted via [Alchemy](../../core-rules/alchemy.md)

## Notes

- The vial is inert unless destroyed.
  - Unless its hp are exhausted, the vial can be thrown from a certain height without exploding.
    - It can also be placed on a fire surface, though it may explode immediately upon doing so.
  - Given its mass, it only takes 1 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage from being [thrown](../../features/actions/throw.md).
  - For [Falling damage](../../core-rules/falling-damage.md) to deal the remaining 3 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage, a height of roughly 13 m (43 ft) is required.

## Bugs

- Damage rolls are not actually doubled (critical hit) against objects and environments. Instead, an additional 23 [Force](../../core-rules/damage-types/force.md) is dealt.
