---
id: hamarhraft
title_en: Hamarhraft
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Hamarhraft
source_revision: 419287
source_lastmod: '2026-11-26T22:39:58Z'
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
- Sources of Thunder damage
- Thunder set
uids:
- MAG_Mobility_ExplosionOnJump_Maul
- efb003c3-af98-43d7-bcf4-af29702fb531
- MAG_Mobility_ExplosionOnJump_Maul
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
  - UID MAG_Mobility_ExplosionOnJump_Maul UUID efb003c3-af98-43d7-bcf4-af29702fb531 Stats MAG_Mobility_ExplosionOnJump_Maul
---

# Hamarhraft

Hamarhraft is an uncommon [Maul](../other/mauls.md) that deals Thunder damage in an area around the wielder when they land a [Jump](../../features/actions/jump.md).

The Dwarven grammar is garbled, but the weapon's name suggests something about the importance of first impressions.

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
  - UID `MAG_Mobility_ExplosionOnJump_Maul` UUID `efb003c3-af98-43d7-bcf4-af29702fb531` Stats `MAG_Mobility_ExplosionOnJump_Maul`

### Special

**The holder of this item gains:**

- **[Shockwave](../../features/passive/shockwave.md)**: When the wearer [Jumps](../../features/actions/jump.md), they deal 1d4 [Thunder](../../core-rules/damage-types/thunder.md) damage in a 3 m (10 ft) radius upon landing.

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Backbreaker](../../features/actions/backbreaker.md) (Action)**: Put extra force behind your strike to possibly knock your enemy [Prone](../../conditions/prone.md). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Waukeen's Rest](https://bg3.wiki/wiki/Waukeen's_Rest) X: -85 Y: 631: in a gilded chest in one of the burning rooms on the top floor of the inn

## Notes

- If the party long rest after saving [Florrick](../../creatures/florrick.md) and [Benryn](https://bg3.wiki/wiki/Benryn), the fire in the building is extinguished and the chest is destroyed, but the weapon inside is still intact and can be picked up.
- Because [Shockwave](../../features/passive/shockwave.md) triggers on every [Jump](../../features/actions/jump.md) taken during a turn, wielding this weapon while using [Step of the Wind](../../conditions/step-of-the-wind.md) allows for many triggers of Shockwave in one turn.
- [Shockwave](../../features/passive/shockwave.md) does not require a jump in order to trigger. It can also trigger when landing from [Fly](../../disambiguation/fly.md) and actions with similar effects but different names.
- This item pairs well with [Crusher's Ring](../rings/crushers-ring.md) and / or [Eagle Heart](../../features/passive/eagle-heart.md).

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
