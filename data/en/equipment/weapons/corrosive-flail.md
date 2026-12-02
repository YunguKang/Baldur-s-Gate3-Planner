---
id: corrosive-flail
title_en: Corrosive Flail
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Corrosive_Flail
source_revision: 417318
source_lastmod: '2026-11-25T16:26:56Z'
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
- Sources of Acid damage
- Acid set
uids:
- MAG_Corrosive_Flail
- 0a44de18-b355-4692-9256-d920b9bb25b7
- MAG_Corrosive_Flail
properties:
  Damage: 1d8 + 1 (2~9) + Strength modifier Bludgeoning
  Details:
  - Flails
  - 'Rarity: Rare'
  - 'Enchantment: + 1'
  - One-Handed
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 310 gp'
  - UID MAG_Corrosive_Flail UUID 0a44de18-b355-4692-9256-d920b9bb25b7 Stats MAG_Corrosive_Flail
---

# Corrosive Flail

Corrosive Flail is a rare +1 [Flail](../other/flails.md) that grants a special weapon action, [Corrosive Strike](../../features/actions/corrosive-strike.md).

Acid was long ago abandoned by assassins, who found poison much more reliable in spiking their target's drinks. The acid kept melting the chalices.

## Properties

- **Damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Flails](../other/flails.md)
  - Rarity: Rare
  - Enchantment: **+ 1**
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 310 gp
  - UID `MAG_Corrosive_Flail` UUID `0a44de18-b355-4692-9256-d920b9bb25b7` Stats `MAG_Corrosive_Flail`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Weakening Strike](../../features/actions/weakening-strike.md) (Action)**: Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](https://bg3.wiki/wiki/Weak_Grip_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Corrosive Strike](../../features/actions/corrosive-strike.md) (Action)**: Deal additional [Acid](../../core-rules/damage-types/acid.md) damage equal to your [Proficiency Bonus](../../core-rules/proficiency.md). On a hit, create a pool of acid around the target which reduces [Armour Class](../../core-rules/armour-class.md) by 2. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Ebonlake Grotto](../../unsorted/ebonlake-grotto.md) X: -55 Y: -93: Sold by [Derryth Bonecloak](../../creatures/derryth-bonecloak.md) in the [Underdark](../../locations/underdark.md)

## Notes

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

*Notes included from [Corrosive Strike](../../features/actions/corrosive-strike.md):*

- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 1.5 m (5 ft) surface radius around that target, including allies. Additional acid pools are then spawned for each creature and object struck this way.

## Bugs

- When dual-wielding a flail or morningstar with a non-Tenacity weapon using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, Tenacity can be triggered by missing an attack with the non-Tenacity weapon, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage regardless of the weapon used.
  - Some non-Tenacity weapons can trigger their on-hit effects via Tenacity as well, such as the [Ritual Dagger](ritual-dagger.md) and [Loviatar's Scourge](loviatars-scourge.md).

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
