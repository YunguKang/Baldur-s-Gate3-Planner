---
id: orthon-explosive
title_en: Orthon Explosive
section: items/consumables
source_url: https://bg3.wiki/wiki/Orthon_Explosive
source_revision: 447399
source_lastmod: '2026-11-24T21:44:39Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Grenades
- Common items
- Sources of Fire damage
uids:
- QUEST_HAV_InfernalReward_004
- b9eeaebb-9b00-4552-940f-5d829a66e8cb
- OBJ_Bomb_Orthon
---

# Orthon Explosive

> Not to be confused with [Orthonic Handbomb](orthonic-handbomb.md)

**Orthon Explosive** is a [Consumable](consumables.md) ([Grenade](grenades.md)) item. It can be [thrown](../../features/actions/throw.md) and [explodes](explosives.md) on impact.

Deals Fire and Thunder damage to nearby objects and knocks them back.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 16 gp
- UID `QUEST_HAV_InfernalReward_004` UUID `b9eeaebb-9b00-4552-940f-5d829a66e8cb` Stats `OBJ_Bomb_Orthon`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a bomb that explodes on impact

## When thrown

[Hell's Furnace](../../features/actions/hells-furnace.md) (Action)

Fling an explosive that damages creatures and objects. Creatures struck by the blast are stricken with [Fiendish Fire](../../conditions/infernal-burning.md) and cannot regain [hit points](../../core-rules/hit-points.md).

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- AoE: 4 m (13 ft) Radius

## Condition: Infernal Burning

**[Infernal Burning](../../conditions/infernal-burning.md)**

Duration: 3 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affected entity takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage on their turn and cannot recover [hit points](../../core-rules/hit-points.md).

## Where to find

- Crafted from [Devilfoil Masks](../../equipment/headwear/devilfoil-mask.md) by [Dammon](../../creatures/dammon.md) at the [Last Light Inn](../../locations/last-light-inn.md), [Shadow-Cursed Lands](../../locations/shadow-cursed-lands.md)

## Notes

- This item cannot be bought or crafted via [Alchemy](../../core-rules/alchemy.md).
- A maximum of four can be crafted by Dammon.

## Bugs

- Due to a script used in the `Item Template`, kills with this grenade *do not* reward [experience](../../core-rules/experience.md).
- The in-game description mentions thunder damage and knock back, but it does neither.
- Most characters do not respond or turn hostile when their allies are damaged or even killed by this item's explosion, including the chain explosions caused by it.
