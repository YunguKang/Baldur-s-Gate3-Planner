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

Corrosive Flail is a rare +1 [Flail](https://bg3.wiki/wiki/Flails) that grants a special weapon action, [Corrosive Strike](https://bg3.wiki/wiki/Corrosive_Strike).

Acid was long ago abandoned by assassins, who found poison much more reliable in spiking their target's drinks. The acid kept melting the chalices.

## Properties

- **Damage**: 1d8 + 1 (2~9) + [Strength modifier](https://bg3.wiki/wiki/Damage_Roll#Modifiers) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - [Flails](https://bg3.wiki/wiki/Flails)
  - Rarity: Rare
  - Enchantment: **+ 1**
  - One-Handed
  - [Dippable](https://bg3.wiki/wiki/Dip)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 310 gp
  - UID `MAG_Corrosive_Flail` UUID `0a44de18-b355-4692-9256-d920b9bb25b7` Stats `MAG_Corrosive_Flail`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](https://bg3.wiki/wiki/Tenacity)**: When you miss a melee attack, you deal [Strength](https://bg3.wiki/wiki/Strength) [Modifier](https://bg3.wiki/wiki/Modifier) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](https://bg3.wiki/wiki/Proficiency), equip in **main hand** to gain:*

- **[Concussive Smash](https://bg3.wiki/wiki/Concussive_Smash) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](https://bg3.wiki/wiki/Dazed_(Condition)) them. (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

- **[Weakening Strike](https://bg3.wiki/wiki/Weakening_Strike) (Action)**: Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](https://bg3.wiki/wiki/Weak_Grip_(Condition)). (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

### Special weapon actions

This weapon also grants the following:

- **[Corrosive Strike](https://bg3.wiki/wiki/Corrosive_Strike) (Action)**: Deal additional [Acid](https://bg3.wiki/wiki/Acid) damage equal to your [Proficiency Bonus](https://bg3.wiki/wiki/Proficiency_Bonus). On a hit, create a pool of acid around the target which reduces [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2. (Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest).)

## Where to find

- [Ebonlake Grotto](https://bg3.wiki/wiki/Ebonlake_Grotto) X: -55 Y: -93: Sold by [Derryth Bonecloak](https://bg3.wiki/wiki/Derryth_Bonecloak) in the [Underdark](https://bg3.wiki/wiki/Underdark)

## Notes

*Notes included from [Tenacity](https://bg3.wiki/wiki/Tenacity):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](https://bg3.wiki/wiki/Callous_Glow_Ring), [weapon coatings](https://bg3.wiki/wiki/Coatings), or any infusion from the [Ring of Elemental Infusion](https://bg3.wiki/wiki/Ring_of_Elemental_Infusion).

*Notes included from [Corrosive Strike](https://bg3.wiki/wiki/Corrosive_Strike):*

- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 1.5 m (5 ft) surface radius around that target, including allies. Additional acid pools are then spawned for each creature and object struck this way.

## Bugs

- When dual-wielding a flail or morningstar with a non-Tenacity weapon using the [Dual Wielder](https://bg3.wiki/wiki/Dual_Wielder) feat, Tenacity can be triggered by missing an attack with the non-Tenacity weapon, dealing [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) damage regardless of the weapon used.
  - Some non-Tenacity weapons can trigger their on-hit effects via Tenacity as well, such as the [Ritual Dagger](https://bg3.wiki/wiki/Ritual_Dagger) and [Loviatar's Scourge](https://bg3.wiki/wiki/Loviatar%27s_Scourge).

*Bugs included from [Tenacity](https://bg3.wiki/wiki/Tenacity):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
