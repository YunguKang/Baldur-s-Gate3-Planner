---
id: doom-hammer
title_en: Doom Hammer
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Doom_Hammer
source_revision: 417889
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Mauls
- Uncommon items
- Sources of Bludgeoning damage
uids:
- UNI_DoomHammer
- 2f481fef-1877-4eac-820d-dc3210ff0b36
- UNI_DoomHammer
properties:
  Damage: 2d6 (2~12) + Strength modifier Bludgeoning
  Details:
  - Mauls
  - 'Rarity: Uncommon'
  - 'Enchantment: None'
  - Two-Handed
  - Dippable
  - Consumable by Gale
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 4.5 kg (9 lb)'
  - 'Price: 65 gp'
  - UID UNI_DoomHammer UUID 2f481fef-1877-4eac-820d-dc3210ff0b36 Stats UNI_DoomHammer
---

# Doom Hammer

Doom Hammer is an uncommon [maul](../other/mauls.md) that afflicts targets with [Bone Chilled](https://bg3.wiki/wiki/Bone_Chilled) condition on each successful hit.

Bringer of that which it is.

## Properties

- **Damage**: 2d6 (2~12) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Mauls](../other/mauls.md)
  - Rarity: Uncommon
  - Enchantment: None
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Dippable](../../features/actions/dip.md)
  - [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)
  - Melee: 1.5 m (5 ft)
  - Weight: 4.5 kg (9 lb)
  - Price: 65 gp
  - UID `UNI_DoomHammer` UUID `2f481fef-1877-4eac-820d-dc3210ff0b36` Stats `UNI_DoomHammer`

### Special

**The holder of this item gains:**

- **[Edge of Terror](../../features/passive/edge-of-terror.md)**: Each strike fills the target with a chilling dread that prevents it from regaining [hit points](../../core-rules/hit-points.md). Undead creatures also get [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md).

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Backbreaker](../../features/actions/backbreaker.md) (Action)**: Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Bone Chilled

**[Bone Chilled](https://bg3.wiki/wiki/Bone_Chilled)**

Duration: 2 turns

- Can not regain [hit points](../../core-rules/hit-points.md).
- Cannot help [Downed](../../conditions/downed.md) characters.
- If Undead, has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md).

## Where to find

- [Goblin Camp](../../locations/goblin-camp.md) X: -99 Y: 424: Sold by [Grat the Trader](https://bg3.wiki/wiki/Grat)

## Notes

- Damage from [Tenacity](../../features/passive/tenacity.md) still applies the [Bone Chilled](https://bg3.wiki/wiki/Bone_Chilled) effect, effectively giving the hammer a 100% chance of applying it per strike. This makes it exceptional for fights against enemies with healing mechanics, such as the [Apostle of Myrkul](https://bg3.wiki/wiki/Apostle_of_Myrkul).

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
