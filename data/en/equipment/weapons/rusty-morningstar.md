---
id: rusty-morningstar
title_en: Rusty Morningstar
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Rusty_Morningstar
source_revision: 422553
source_lastmod: '2026-10-19T15:37:40Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Morningstars
- Common items
- Sources of Piercing damage
uids:
- WPN_HUM_Morningstar_A_0_Rusty_A
- f8856d2d-ffda-417c-b7a8-c7aa757903b7
- WPN_Morningstar_Rusty
properties:
  Damage: 1d8 (1~8) + Strength modifier Piercing
  Details:
  - Morningstars
  - 'Rarity: Common'
  - 'Enchantment: None'
  - One-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 5 gp'
  - UID WPN_HUM_Morningstar_A_0_Rusty_A UUID f8856d2d-ffda-417c-b7a8-c7aa757903b7 Stats WPN_Morningstar_Rusty
---

# Rusty Morningstar

**Rusty Morningstar** is a common variant of the [Morningstars](../other/morningstars.md) family of weapons. It is a [martial melee weapon](weapons.md) wielded in one hand.

The heavy head of this steel star is malefic with rust.

## Properties

- **Damage**: 1d8 (1~8) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Morningstars](../other/morningstars.md)
  - Rarity: Common
  - Enchantment: None
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 5 gp
  - UID `WPN_HUM_Morningstar_A_0_Rusty_A` UUID `f8856d2d-ffda-417c-b7a8-c7aa757903b7` Stats `WPN_Morningstar_Rusty`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Heartstopper](../../features/actions/heartstopper.md) (Action)**: Smash an enemy's chest in and possibly inflict [Chest Trauma](https://bg3.wiki/wiki/Chest_Trauma_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- On a large pile of discarded weapons and armour near the [Rivington](../../locations/rivington.md) gate at X: 10 Y: -131

## Notes

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

- When dual-wielding a flail or morningstar with a non-Tenacity weapon using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, Tenacity can be triggered by missing an attack with the non-Tenacity weapon, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage regardless of the weapon used.
  - Some non-Tenacity weapons can trigger their on-hit effects via Tenacity as well, such as the [Ritual Dagger](ritual-dagger.md) and [Loviatar's Scourge](loviatars-scourge.md).

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
