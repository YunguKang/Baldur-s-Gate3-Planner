---
id: corpsegrinder
title_en: Corpsegrinder
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Corpsegrinder
source_revision: 417313
source_lastmod: '2026-11-08T20:08:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Mauls
- Rare items
- Sources of Bludgeoning damage
- Sources of Thunder damage
- Thunder set
uids:
- MAG_SWA_Roaring_Maul
- c1aa1bf6-2bb8-4472-9e18-b5285101c4b3
properties:
  Damage: 2d6 + 2 (4~14) + Strength modifier Bludgeoning
  Extra damage: 1d4 (1~4) Thunder
  Details:
  - Mauls
  - 'Rarity: Rare'
  - 'Enchantment: + 2'
  - Two-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 4.5 kg (9 lb)'
  - 'Price: 190 gp'
  - UID MAG_SWA_Roaring_Maul UUID c1aa1bf6-2bb8-4472-9e18-b5285101c4b3
---

# Corpsegrinder

Corpsegrinder is a rare +2 [Maul](../other/mauls.md) that deals additional Thunder damage and grants its wielder the [Grand Slam](../../features/actions/grand-slam.md) weapon action.

Reliable and trustworthy, you could not hope for more respectable company than this maul whilst traversing the forlorn places of the world.

## Properties

- **Damage**: 2d6 + 2 (4~14) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Extra damage**: 1d4 (1~4) [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [Mauls](../other/mauls.md)
  - Rarity: Rare
  - Enchantment: **+ 2**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 4.5 kg (9 lb)
  - Price: 190 gp
  - UID `MAG_SWA_Roaring_Maul` UUID `c1aa1bf6-2bb8-4472-9e18-b5285101c4b3`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Backbreaker](../../features/actions/backbreaker.md) (Action)**: Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Grand Slam](../../features/actions/grand-slam.md) (Action)**: Slam your weapon into the ground, dealing additional [Thunder](../../core-rules/damage-types/thunder.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md), thunderously impacting nearby foes and possibly pushing them away. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Western Beach](../../locations/western-beach.md) X: -222 Y: 93: Carried by [Cairos](../../creatures/cairos.md) at the beaches west of [Rivington](../../locations/rivington.md)

## Notes

- This weapon's name is likely an homage to the song *"Hammer Smashed Face"* by Cannibal Corpse, whose vocalist goes by the stage name "Corpsegrinder".

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

*Notes included from [Grand Slam](../../features/actions/grand-slam.md):*

- This action does not count as an attack for the purposes of [Extra Attack](../../features/passive/extra-attack.md) and requires the wielder's full [Action](../../core-rules/resources.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.

*Bugs included from [Grand Slam](../../features/actions/grand-slam.md):*

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](https://bg3.wiki/wiki/Arcane_Synergy_(Condition))
  - [Great Weapon Master: All In](../../features/passive/great-weapon-master-all-in.md)
  - [Hunter's Mark](../../spells/level-1/hunters-mark.md)
  - [Wrath](https://bg3.wiki/wiki/Wrath_(Condition))
- Despite the tooltip warning, [Large](https://bg3.wiki/wiki/Large) and bigger sized targets are pushed back.
- The combat log erroneously shows the formula for [spell save DC](../../core-rules/dice-rolls.md) in the saving throw, often showing a calculation that does not add up to the final DC. The actual value is calculated using [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC).
- Creatures knocked off ledges will not receive fall damage.
