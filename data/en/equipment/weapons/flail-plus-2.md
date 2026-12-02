---
id: flail-plus-2
title_en: Flail +2
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Flail_+2
source_revision: 418563
source_lastmod: '2026-10-25T16:20:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Flails
- Rare items
- Sources of Bludgeoning damage
uids:
- WPN_HUM_Flail_A_2
- 23ab9011-ef66-463e-a8ee-012321be6d1c
- WPN_Flail_2
properties:
  Damage: 1d8 + 2 (3~10) + Strength modifier Bludgeoning
  Details:
  - Flails
  - 'Rarity: Rare'
  - 'Enchantment: + 2'
  - One-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 155 gp'
  - UID WPN_HUM_Flail_A_2 UUID 23ab9011-ef66-463e-a8ee-012321be6d1c Stats WPN_Flail_2
---

# Flail +2

**Flail +2** is a rare, moderately enchanted (+2) variant of the [Flails](../other/flails.md) family of weapons. It is a [martial melee weapon](weapons.md) wielded in one hand.

The flail sits heavy in your hand - the weight of steel and magic.

## Properties

- **Damage**: 1d8 + 2 (3~10) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Flails](../other/flails.md)
  - Rarity: Rare
  - Enchantment: **+ 2**
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 155 gp
  - UID `WPN_HUM_Flail_A_2` UUID `23ab9011-ef66-463e-a8ee-012321be6d1c` Stats `WPN_Flail_2`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Weakening Strike](../../features/actions/weakening-strike.md) (Action)**: Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](https://bg3.wiki/wiki/Weak_Grip_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- Carried by the [Blasphemous Acolyte](https://bg3.wiki/wiki/Blasphemous_Acolyte) in the final fight [Atop the Netherbrain](../../quests/confront-the-elder-brain.md) if a cleric is in the party

## Notes

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

- When dual-wielding a flail or morningstar with a non-Tenacity weapon using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, Tenacity can be triggered by missing an attack with the non-Tenacity weapon, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage regardless of the weapon used.
  - Some non-Tenacity weapons can trigger their on-hit effects via Tenacity as well, such as the [Ritual Dagger](ritual-dagger.md) and [Loviatar's Scourge](loviatars-scourge.md).

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
