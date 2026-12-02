---
id: the-sacred-star
title_en: The Sacred Star
section: equipment/weapons
source_url: https://bg3.wiki/wiki/The_Sacred_Star
source_revision: 438138
source_lastmod: '2026-11-26T19:45:05Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Morningstars
- Very rare items
- Sources of Piercing damage
- Sources of Bludgeoning damage
- Sources of Radiant damage
- Cleric set
- Luminous set
uids:
- MAG_RadiantLight_Morningstar
- 5637bf93-ebd4-4170-a251-d77d9687c58a
- MAG_RadiantLight_Morningstar
properties:
  Damage: 1d8 + 2 (3~10) + Strength modifier Piercing
  Extra damage: 1d4 (1~4) Radiant
  Details:
  - Morningstars
  - 'Rarity: Very rare'
  - 'Enchantment: + 2'
  - One-Handed
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.8 kg (1.6 lb)'
  - 'Price: 770 gp'
  - UID MAG_RadiantLight_Morningstar UUID 5637bf93-ebd4-4170-a251-d77d9687c58a Stats MAG_RadiantLight_Morningstar
---

# The Sacred Star

The Sacred Star is a very rare +2 [Morningstar](../other/morningstars.md) that applies [Radiating Orb](../../conditions/radiating-orb.md) on hit and possibly [turns](../../conditions/turned.md) the target if it is [Undead](../../races/undead.md). It also grants the [Dawnburst Strike](../../features/actions/dawnburst-strike.md) weapon action.

The power of this item lies in belief, though not in any god. This item believes that it's very good at hitting things, so it is. Belief is quite powerful when it comes to violence.

## Properties

- **Damage**: 1d8 + 2 (3~10) + [Strength modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Extra damage**: 1d4 (1~4) [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [Morningstars](../other/morningstars.md)
  - Rarity: Very rare
  - Enchantment: **+ 2**
  - One-Handed
  - Melee: 1.5 m (5 ft)
  - Weight: 0.8 kg (1.6 lb)
  - Price: 770 gp
  - UID `MAG_RadiantLight_Morningstar` UUID `5637bf93-ebd4-4170-a251-d77d9687c58a` Stats `MAG_RadiantLight_Morningstar`

### Special

**The holder of this item gains:**

- **[Radiant Strike](../../features/passive/radiant-strike.md)**: On a hit, inflict 1 turn of [Radiating Orb](../../conditions/radiating-orb.md) upon the target.

- **[Sanctified Weapon](../../features/passive/sanctified-weapon.md)**: Undead creatures struck by this weapon are possibly [Turned](../../conditions/turned.md).

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Heartstopper](../../features/actions/heartstopper.md) (Action)**: Smash an enemy's chest in and possibly inflict [Chest Trauma](https://bg3.wiki/wiki/Chest_Trauma_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Dawnburst Strike](../../features/actions/dawnburst-strike.md) (Action)**: Deal additional [Radiant](../../core-rules/damage-types/radiant.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md). On a hit, light erupts around you in a 3 m (10 ft) area. Enemies in the light must succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or be [Blinded](../../conditions/blinded.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Stormshore Tabernacle](../../locations/stormshore-tabernacle.md) X: 107 Y: -22: Sold by [Vicar Humbletoes](../../creatures/humbletoes.md)

## Notes

- Damage from [Tenacity](../../features/passive/tenacity.md) still applies Radiant Strike and Sanctified Weapon's effects.[*verify*]

*Notes included from [Radiant Strike](../../features/passive/radiant-strike.md):*

- Radiant Strike works only for the weapon with the passive feature

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.

*Bugs included from [Dawnburst Strike](../../features/actions/dawnburst-strike.md):*

- The description in-game notes an incorrect [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) save. It requires a weapon action save with a +2 DC bonus.
- Despite the in-game description stating only enemies in the light must save against becoming blinded, the blindness affects all creatures in the area, even allies.
  - Due to a coding error, blindness does not affect the original target of the attack.
- The additional [Radiant](../../core-rules/damage-types/radiant.md) damage is treated as a separate [damage rider source](https://bg3.wiki/wiki/DRS) even in [Honour Mode](../../core-rules/difficulty.md).
