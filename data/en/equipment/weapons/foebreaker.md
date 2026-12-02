---
id: foebreaker
title_en: Foebreaker
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Foebreaker
source_revision: 418649
source_lastmod: '2026-10-26T06:25:55Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Mauls
- Very rare items
- Sources of Bludgeoning damage
uids:
- MAG_TheDestroyer_Maul
- 89eacf71-5bf6-4e7f-ac9d-e2d7d1d6bcb0
- MAG_TheDestroyer_Maul
properties:
  Damage: 2d6 + 2 (4~14) + Strength modifier Bludgeoning
  Details:
  - Mauls
  - 'Rarity: Very rare'
  - 'Enchantment: + 2'
  - Two-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 4.5 kg (9 lb)'
  - 'Price: 480 gp'
  - UID MAG_TheDestroyer_Maul UUID 89eacf71-5bf6-4e7f-ac9d-e2d7d1d6bcb0 Stats MAG_TheDestroyer_Maul
---

# Foebreaker

> Not to be confused with [Faithbreaker](faithbreaker.md)

Foebreaker is a very rare +2 [Maul](../other/mauls.md) that ignores [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) [resistance](../../core-rules/damage.md) of targets.

As heavy and opposed to nonsense as the kitchen cook in most stories about some young adventurous girl going to become a knight or a hedge witch or something. You've got to have a big no nonsense cook. It's like rules.

## Properties

- **Damage**: 2d6 + 2 (4~14) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Mauls](../other/mauls.md)
  - Rarity: Very rare
  - Enchantment: **+ 2**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 4.5 kg (9 lb)
  - Price: 480 gp
  - UID `MAG_TheDestroyer_Maul` UUID `89eacf71-5bf6-4e7f-ac9d-e2d7d1d6bcb0` Stats `MAG_TheDestroyer_Maul`

### Special

**The holder of this item gains:**

- **[Lethal Weapon](../../features/passive/lethal-weapon-bludgeoning.md)**: This weapon ignores [resistance](../../core-rules/resistances.md) to [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Backbreaker](../../features/actions/backbreaker.md) (Action)**: Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Sorcerous Vault](../../locations/sorcerous-vault.md) X: 326 Y: 998: in a hidden chest in the Karsus section

## Notes

- Once in the vault, upon finding the named doors, the party must go through the doors in the following order Silverhand -> Abjuration -> Silver to find a lever to unlock the Karsus vault door. Then the party must go through Demon to return to the starting room and proceed through the opened Karsus door. The chest is invisible and requires [See Invisibility](../../spells/level-2/see-invisibility.md) or [Faerie Fire](../../spells/level-1/faerie-fire.md) to reveal it.

*Notes included from [Lethal Weapon (Bludgeoning)](../../features/passive/lethal-weapon-bludgeoning.md):*

- Lethal Weapon does not bypass *immunity* to [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), only *resistance*.
- Lethal Weapon applies to [Unarmed Strikes](../../features/actions/unarmed-strike.md) made while the weapon is equipped. Most characters cannot make Unarmed Strikes while a melee weapon is equipped in their main hand, but [monks](../../classes/monk.md) who are level 5 or higher can use [Stunning Strike (Unarmed)](../../features/actions/stunning-strike-unarmed.md) or [Martial Arts: Bonus Unarmed Strike](../../features/passive/martial-arts-bonus-unarmed-strike.md) as a [Bonus Action](../../core-rules/resources.md) and gain this benefit.
- Lethal Weapon also causes other sources of Bludgeoning damage from a character with the weapon equipped to ignore resistance. For example, a dual-wielded Bludgeoning damage weapon in melee, the [Dwarven Thrower](dwarven-thrower.md) being [thrown](../weapon-properties/thrown.md), or the spell [Ice Storm](../../spells/level-4/ice-storm.md).

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
