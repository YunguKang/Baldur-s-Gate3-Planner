---
id: argument-solver
title_en: Argument Solver
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Argument_Solver
source_revision: 416057
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon pages with galleries
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Greatclubs
- Uncommon items
- Sources of Bludgeoning damage
- Sources of Poison damage
- Poison set
uids:
- MAG_Poison_Greatclub
- fddc251b-22d8-4036-a9fb-85fba8635cf0
- MAG_Poison_Greatclub
properties:
  Damage: 1d8 + 1 (2~9) + Strength modifier Bludgeoning
  Details:
  - Greatclubs
  - 'Rarity: Uncommon'
  - 'Enchantment: + 1'
  - Two-Handed
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 4.5 kg (9 lb)'
  - 'Price: 65 gp'
  - UID MAG_Poison_Greatclub UUID fddc251b-22d8-4036-a9fb-85fba8635cf0 Stats MAG_Poison_Greatclub
---

# Argument Solver

Argument Solver is an uncommon +1 [Greatclub](../other/greatclubs.md) that grants the wielder the [Poison Mist](../../features/actions/poison-mist.md) weapon action, which deals extra Poison damage and creates a poison cloud.

Few things solve a disagreement faster than displaying a greatclub. And this one reeks, too.

## Properties

- **Damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Greatclubs](../other/greatclubs.md)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 4.5 kg (9 lb)
  - Price: 65 gp
  - UID `MAG_Poison_Greatclub` UUID `fddc251b-22d8-4036-a9fb-85fba8635cf0` Stats `MAG_Poison_Greatclub`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Backbreaker](../../features/actions/backbreaker.md) (Action)**: Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Poison Mist](../../features/actions/poison-mist.md) (Action)**: On a hit, deal extra [Poison](../../core-rules/damage-types/poison.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md) and surround the target in a [noxious cloud](../../core-rules/surfaces/poison-cloud.md) that possibly [Poisons](../../conditions/poisoned.md) those within it. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Moonrise Towers](../../locations/moonrise-towers.md) X: -196 Y: -195: Carried by [Mig](https://bg3.wiki/wiki/Mig) on the main floor

## Notes

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

*Notes included from [Poison Mist](../../features/actions/poison-mist.md):*

- Targets inside the [Poison Cloud](../../core-rules/surfaces/poison-cloud.md) created by Poison Mist roll their saving throws against your [spell save DC](../../core-rules/dice-rolls.md) rather than your [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC).
- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 1.5 m (5 ft) cloud radius around that target, including allies. Additional poison clouds are then spawned for each creature and object struck this way.

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
