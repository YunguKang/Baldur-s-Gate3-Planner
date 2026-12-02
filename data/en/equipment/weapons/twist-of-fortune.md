---
id: twist-of-fortune
title_en: Twist of Fortune
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Twist_of_Fortune
source_revision: 424438
source_lastmod: '2026-11-11T17:04:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Morningstars
- Rare items
- Sources of Piercing damage
- Sources of Bludgeoning damage
uids:
- MAG_TWN_Taxblade_Morningstar
- 12e19834-cf53-4207-93c3-5f0facef5889
- MAG_TWN_Taxblade_Morningstar
properties:
  Damage: 1d8 + 1 (2~9) + Strength modifier Piercing
  Details:
  - Morningstars
  - 'Rarity: Rare'
  - 'Enchantment: + 1'
  - One-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 1.8 kg (3.6 lb)'
  - 'Price: 310 gp'
  - UID MAG_TWN_Taxblade_Morningstar UUID 12e19834-cf53-4207-93c3-5f0facef5889 Stats MAG_TWN_Taxblade_Morningstar
---

# Twist of Fortune

Twist of Fortune is a rare +1 [Morningstar](../other/morningstars.md) with the unique weapon action, [Blood Money](../../features/actions/blood-money.md). When the wielder rolls 2 or less with this weapon's damage die, they reroll and take the new result.

They say rich folk are never truly happy; especially true when they're targeted with this morningstar.

## Properties

- **Damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Morningstars](../other/morningstars.md)
  - Rarity: Rare
  - Enchantment: **+ 1**
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 1.8 kg (3.6 lb)
  - Price: 310 gp
  - UID `MAG_TWN_Taxblade_Morningstar` UUID `12e19834-cf53-4207-93c3-5f0facef5889` Stats `MAG_TWN_Taxblade_Morningstar`

### Special

**The holder of this item gains:**

- **[Twist of Fortune](../../features/passive/twist-of-fortune-passive-feature.md)**: When you roll 2 or less with this weapon's damage die, reroll it and take the new result.

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Heartstopper](../../features/actions/heartstopper.md) (Action)**: Smash an enemy's chest in and possibly inflict [Chest Trauma](https://bg3.wiki/wiki/Chest_Trauma_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Blood Money](../../features/actions/blood-money.md) (Action)**: Strike out greedily, dealing an additional proficiency bonus [Piercing](../../core-rules/damage-types/piercing.md) damage per 300 [gold](../../items/other/gold.md) that the target possesses. The gold will be consumed. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Reithwin Tollhouse](https://bg3.wiki/wiki/Reithwin_Tollhouse) X: -112 Y: -92: Carried by [Gerringothe Thorm](../../creatures/gerringothe-thorm.md)

## Notes

*Notes included from [Twist of Fortune (passive feature)](../../features/passive/twist-of-fortune-passive-feature.md):*

- The Twist of Fortune passive affects all melee damage rolls while equipped, not just damage with Twist of Fortune itself.
- This passive stacks with itself (via a second copy of the weapon using the [Invoke Duplicity](../../features/actions/invoke-duplicity.md) exploit) or by dual wielding with the [Knife of the Undermountain King](knife-of-the-undermountain-king.md). The damage improvement of the second reroll is smaller than the first one.

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

*Notes included from [Blood Money](../../features/actions/blood-money.md):*

- As of Patch 5, this ability consumes gold the target carries in increments of 300 as it is converted to proficiency bonus [Piercing](../../core-rules/damage-types/piercing.md) damage, so a target with 99,999 gold hit by a level 9 character will have around 99 gold left in their inventory after being dealt approximately [99,900/4]=1330 damage from a hit (before any applicable reductions).
- Many bosses and tough enemies in the game can be assassinated with this action by "reverse-pickpocketing" large sums of gold into their inventory.

## Bugs

- When dual-wielding a flail or morningstar with a non-Tenacity weapon using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, Tenacity can be triggered by missing an attack with the non-Tenacity weapon, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage regardless of the weapon used.
  - Some non-Tenacity weapons can trigger their on-hit effects via Tenacity as well, such as the [Ritual Dagger](ritual-dagger.md) and [Loviatar's Scourge](loviatars-scourge.md).

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
