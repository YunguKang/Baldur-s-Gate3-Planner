---
id: maul
title_en: Maul
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Maul
source_revision: 420868
source_lastmod: '2026-10-16T10:42:34Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Mauls
- Common items
- Sources of Bludgeoning damage
uids:
- WPN_Maul
- 5487ceb4-b009-46ae-8ed6-cd3baaf0a18d
properties:
  Damage: 2d6 (2~12) + Strength modifier Bludgeoning
  Details:
  - Mauls
  - 'Rarity: Common'
  - 'Enchantment: None'
  - Two-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 4.5 kg (9 lb)'
  - 'Price: 30 gp'
  - UID WPN_Maul UUID 5487ceb4-b009-46ae-8ed6-cd3baaf0a18d
---

# Maul

> For the equipment type, see [Mauls](../other/mauls.md).

**Maul** is a common variant of the [Mauls](../other/mauls.md) family of weapons.

Hammers like this are used in many dwarven competitions, testing who can throw them the farthest while enduring the most ale.

## Properties

- **Damage**: 2d6 (2~12) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Mauls](../other/mauls.md)
  - Rarity: Common
  - Enchantment: None
  - [Two-Handed](../weapon-properties/two-handed.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 4.5 kg (9 lb)
  - Price: 30 gp
  - UID `WPN_Maul` UUID `5487ceb4-b009-46ae-8ed6-cd3baaf0a18d`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Backbreaker](../../features/actions/backbreaker.md) (Action)**: Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Notes

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
