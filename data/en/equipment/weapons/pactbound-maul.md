---
id: pactbound-maul
title_en: Pactbound Maul
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Pactbound_Maul
source_revision: 421646
source_lastmod: '2026-11-11T18:37:57Z'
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
- Patch 8 content
uids:
- WPN_HUM_Maul_A_Pact
- b92fcaf1-2895-4faa-b952-1d21bf94acba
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
  - 'Price: 0 gp'
  - UID WPN_HUM_Maul_A_Pact UUID b92fcaf1-2895-4faa-b952-1d21bf94acba
---

# Pactbound Maul

A weapon summoned by [Hexblades](../../classes/subclasses/the-hexblade.md) with the [Pact of the Blade](../../features/actions/pact-of-the-blade.md). It uses the wielder's [Charisma modifier](../../core-rules/abilities.md), and its damage is magical.

A summonable maul granted by a warlock's patron. Its surface crackles with interdimensional energy.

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
  - Price: 0 gp
  - UID `WPN_HUM_Maul_A_Pact` UUID `b92fcaf1-2895-4faa-b952-1d21bf94acba`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Backbreaker](../../features/actions/backbreaker.md) (Action)**: Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Hexed Weapon

**[Hexed Weapon](../../conditions/hexed-weapon.md)**

- The warlock bound to this weapon is always [Proficient](../../core-rules/proficiency.md) with it.
- The weapon's damage is magical and uses the warlock's [Charisma](../../core-rules/abilities/charisma.md) modifier.
- When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](../../conditions/hexblades-curse-condition.md) will be applied to the target.

## Where to find

- Summoned by a [Hexblade](../../classes/subclasses/the-hexblade.md) with [Pact of the Blade: Maul](https://bg3.wiki/wiki/Pact_of_the_Blade:_Maul)

## Notes

- This pact weapon option is exclusive to [Hexblades](../../classes/subclasses/the-hexblade.md). Warlocks of other subclasses with [Pact of the Blade](../../features/actions/pact-of-the-blade.md) cannot summon this weapon.

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
