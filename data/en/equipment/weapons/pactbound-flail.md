---
id: pactbound-flail
title_en: Pactbound Flail
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Pactbound_Flail
source_revision: 421643
source_lastmod: '2026-11-11T18:37:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Flails
- Common items
- Sources of Bludgeoning damage
- Patch 8 content
uids:
- WPN_HUM_Flail_A_Pact
- 02376e06-56bf-429b-890f-e52f5d275262
- WPN_Flail_Pact
properties:
  Damage: 1d8 (1~8) + Strength modifier Bludgeoning
  Details:
  - Flails
  - 'Rarity: Common'
  - 'Enchantment: None'
  - One-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 0 gp'
  - UID WPN_HUM_Flail_A_Pact UUID 02376e06-56bf-429b-890f-e52f5d275262 Stats WPN_Flail_Pact
---

# Pactbound Flail

A weapon summoned by [Hexblades](../../classes/subclasses/the-hexblade.md) with the [Pact of the Blade](../../features/actions/pact-of-the-blade.md). It uses the wielder's [Charisma modifier](../../core-rules/abilities.md), and its damage is magical.

A summonable flail granted by a warlock's patron. Its surface crackles with interdimensional energy.

## Properties

- **Damage**: 1d8 (1~8) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Flails](../other/flails.md)
  - Rarity: Common
  - Enchantment: None
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 0 gp
  - UID `WPN_HUM_Flail_A_Pact` UUID `02376e06-56bf-429b-890f-e52f5d275262` Stats `WPN_Flail_Pact`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Weakening Strike](../../features/actions/weakening-strike.md) (Action)**: Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](https://bg3.wiki/wiki/Weak_Grip_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Hexed Weapon

**[Hexed Weapon](../../conditions/hexed-weapon.md)**

- The warlock bound to this weapon is always [Proficient](../../core-rules/proficiency.md) with it.
- The weapon's damage is magical and uses the warlock's [Charisma](../../core-rules/abilities/charisma.md) modifier.
- When the warlock attacks with this weapon, there is a chance that [Hexblade's Curse](../../conditions/hexblades-curse-condition.md) will be applied to the target.

## Where to find

- Summoned by a [Hexblade](../../classes/subclasses/the-hexblade.md) with [Pact of the Blade: Flail](https://bg3.wiki/wiki/Pact_of_the_Blade:_Flail)

## Notes

- This pact weapon option is exclusive to [Hexblades](../../classes/subclasses/the-hexblade.md). Warlocks of other subclasses with [Pact of the Blade](../../features/actions/pact-of-the-blade.md) cannot summon this weapon.

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

- When dual-wielding a flail or morningstar with a non-Tenacity weapon using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, Tenacity can be triggered by missing an attack with the non-Tenacity weapon, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage regardless of the weapon used.
  - Some non-Tenacity weapons can trigger their on-hit effects via Tenacity as well, such as the [Ritual Dagger](ritual-dagger.md) and [Loviatar's Scourge](loviatars-scourge.md).

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
