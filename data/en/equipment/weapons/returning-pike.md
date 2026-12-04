---
id: returning-pike
title_en: Returning Pike
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Returning_Pike
source_revision: 422338
source_lastmod: '2026-11-07T09:03:10Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Pikes
- Uncommon items
- Sources of Piercing damage
- Homing weapons
uids:
- MAG_Throwable_Pike
- 1047ac9f-7860-44fd-9154-0f06fe64936c
- MAG_Throwable_Pike
properties:
  Damage: 1d10 + 1 (2~11) + Strength modifier Piercing
  Details:
  - Pikes
  - 'Rarity: Uncommon / Rare H'
  - 'Enchantment: + 1'
  - Two-Handed
  - Extra Reach
  - Thrown
  - Dippable
  - 'Range: 2.5 m (8 ft)'
  - 'Weight: 8.1 kg (16.2 lb)'
  - 'Price: 65 gp / 250 gp H'
  - UID MAG_Throwable_Pike UUID 1047ac9f-7860-44fd-9154-0f06fe64936c Stats MAG_Throwable_Pike
---

# Returning Pike

Returning Pike is an uncommon +1 [Pike](../other/pikes.md) that returns to the wielder automatically after being thrown.

A 'Crazy Wilbur' is a technique invented by the dwarvish Ticklebeard Clan. It involves getting your larger enemies to swallow your weapon, then calling it back to you - as messily as possible.

## Properties

- **Damage**: 1d10 + 1 (2~11) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Pikes](../other/pikes.md)
  - Rarity: Uncommon / Rare (Honour mode only)
  - Enchantment: **+ 1**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Extra Reach](../weapon-properties/extra-reach.md)
  - [Thrown](../weapon-properties/thrown.md)
  - [Dippable](../../features/actions/dip.md)
  - Range: 2.5 m (8 ft)
  - Weight: 8.1 kg (16.2 lb)
  - Price: 65 gp / 250 gp (Honour mode only)
  - UID `MAG_Throwable_Pike` UUID `1047ac9f-7860-44fd-9154-0f06fe64936c` Stats `MAG_Throwable_Pike`

### Special

**The holder of this item gains:**

- **[Homing Weapon](../../features/passive/homing-weapon.md)**: This weapon will return to its owner when thrown.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Brace (Melee)](../../features/actions/brace-melee.md) (Movement Speed)**: Spend 6 m (20 ft) of your [movement](../../core-rules/resources.md). For the rest of your turn, roll melee damage twice and use the highest result. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Rush Attack](../../features/actions/rush-attack.md) (Action)**: Charge forward and attack the first enemy in your way, possibly pushing them [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Goblin Camp](../../locations/goblin-camp.md) X: -99 Y: 424: Sold by [Grat the Trader](../../creatures/grat.md)

## Notes

- Returning Pike is the only pike in the game with the [Thrown](../weapon-properties/thrown.md) property.
- Returning Pike is automatically equipped to the *Main Hand* (melee) of the thrower after being thrown even if it was not already equipped, potentially replacing any currently equipped melee weapons. This can allow for swapping weapons in combat without using an action.
- With higher than normal base damage for a thrown weapon (d10 versus a typical d8 or d6) and its [returning](../../features/passive/homing-weapon.md) property, the Returning Pike works well early in the game with [Tavern Brawler](../../features/passive/tavern-brawler.md) and [Enraged Throw](../../features/actions/enraged-throw.md).

## Bugs

*Bugs included from [Homing Weapon](../../features/passive/homing-weapon.md):*

- Once a weapon with the Homing Weapon passive is dropped, this passive will not show if the weapon is examined while it is on the ground. Additionally, when a dropped weapon with this passive is subsequently picked up and thrown (regardless of which character throws it), it will return to the *Main Hand* (melee) of the character who initially dropped the item.
