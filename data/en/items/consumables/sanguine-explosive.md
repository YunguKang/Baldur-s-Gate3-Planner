---
id: sanguine-explosive
title_en: Sanguine Explosive
section: items/consumables
source_url: https://bg3.wiki/wiki/Sanguine_Explosive
source_revision: 447388
source_lastmod: '2026-11-26T19:44:33Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Grenades
- Common items
- Sources of Force damage
- Sources of Fire damage
uids:
- WPN_Grenade_BloodSurface
- 7821978d-c720-4651-9693-936960145636
- OBJ_Bomb_Orthon
---

# Sanguine Explosive

**Sanguine Explosive** is a [Consumable](consumables.md) ([Grenade](grenades.md)) which can be [thrown](../../features/actions/throw.md) and [explodes](explosives.md) on impact.

Create a surface of blood.

## Properties

- [Grenades](grenades.md)
- Single Use
- Rarity: Common
- Weight: 0.3 kg (0.6 lb)
- Price: 16 gp
- UID `WPN_Grenade_BloodSurface` UUID `7821978d-c720-4651-9693-936960145636` Stats `OBJ_Bomb_Orthon`

### Effect

[Action](../../core-rules/resources.md) - [Throw](../../features/actions/throw.md) a vial that explodes on impact

## When thrown

[Fiendish Flameblast](../../features/actions/fiendish-flameblast.md) (Bonus Action)

Explode in a powerful blast that ignites creatures with [Burning](../../conditions/burning-orthonic.md).

- [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md)
- AoE: 2 m (7 ft) Radius

## Where to find

- Sold by [Araj Oblodra](../../creatures/araj-oblodra.md) in the [Lower City](../../locations/lower-city.md) if a character allows her to take their blood after drinking the [Mysterious Potion](mysterious-potion.md)

## Notes

- It is possible to donate blood to Araj Oblodra once per long rest. Although Araj does not mention this, upon each occasion of donating she gains two Sanguine Explosives to sell; the explosives are in her trade list after donating.
- This item is functionally similar to the [Orthonic Handbomb](orthonic-handbomb.md), though it lacks the [Quickly Ticking Mine](../../conditions/quickly-ticking-mine.md) condition.

## Bugs

- Due to a script used in the `Item Template`, kills with this grenade *do not* reward [experience](../../core-rules/experience.md).
- When using [Throw](../../features/actions/throw.md), the radius appears to be 4 m / 13 ft, but the actual radius is only 2 m / 7 ft.
- Most characters do not respond or turn hostile when their allies are damaged or even killed by this item's explosion, including the chain explosions caused by it.
