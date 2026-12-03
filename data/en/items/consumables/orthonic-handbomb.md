---
id: orthonic-handbomb
title_en: Orthonic Handbomb
section: items/consumables
source_url: https://bg3.wiki/wiki/Orthonic_Handbomb
source_revision: 447396
source_lastmod: '2026-11-26T19:44:33Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Item pages with galleries
- Bugs
- Grenades
- Common items
- Sources of Fire damage
- Sources of Force damage
uids:
- GRN_Bomb_Orthon
- 29d32b36-390f-4fe8-b27b-931393d76c2a
- OBJ_Bomb_Orthon
---

# Orthonic Handbomb

> Not to be confused with [Orthon Explosive](orthon-explosive.md)

**Orthonic Handbomb** is a [Consumable](consumables.md) ([Grenade](grenades.md)) that can be [thrown](../../features/actions/throw.md) and [Explodes](../../features/actions/fiendish-flameblast.md) on impact.

Deals Fire and Force damage to nearby objects and knocks them back.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 16 gp
- UID `GRN_Bomb_Orthon` UUID `29d32b36-390f-4fe8-b27b-931393d76c2a` Stats `OBJ_Bomb_Orthon`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a bomb that explodes on impact

## When thrown

[Fiendish Flameblast](../../features/actions/fiendish-flameblast.md) (Bonus Action)

Explode in a powerful blast that ignites creatures with [Burning](../../conditions/burning-orthonic.md).

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- AoE: 2 m (7 ft) Radius

## Where to find

- Carried and used by [Yurgir](../../creatures/yurgir.md) in the [Gauntlet of Shar](../../locations/gauntlet-of-shar.md)

## Notes

- This grenade gains [Quickly Ticking Mine](../../conditions/quickly-ticking-mine.md) after spending one turn with [Ticking Mine](../../conditions/ticking-mine.md) on the ground. A red circle is added as a visual cue, denoting its blast radius. If picked up in this state, it explodes in the owner's inventory.
- If picked up immediately, it can be safely used as a grenade even after the battle is over. If there is still [Quickly Ticking Mine](../../conditions/quickly-ticking-mine.md) condition in the item tooltip, dropping it on the ground causes it to automatically explode after 2 turns.
- Due to a script used in the `Item Template`, kills with this grenade *do not* reward [experience](../../core-rules/experience.md).

## Bugs

- When using [Throw](../../features/actions/throw.md), the radius looks like 4 m (13 ft), but the actual radius is only 2 m (7 ft), the same as the [Water](../../core-rules/surfaces/water-surface.md) surface created by throwing a water bottle.
- Most characters do not respond or turn hostile when their allies are damaged or even killed by this item's explosion, including the chain explosions caused by it.
- The in-game description mentions thunder damage and knock back, but it does neither.
- When picked up and viewed in inventory, the tooltip window lacks an item icon.
- The spell description for this grenade states it should apply [Infernal Burning](../../conditions/infernal-burning.md), but it instead applies [Burning (Orthonic)](../../conditions/burning-orthonic.md).
