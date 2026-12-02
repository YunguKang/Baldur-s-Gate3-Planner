---
id: myrkulite-scourge
title_en: Myrkulite Scourge
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Myrkulite_Scourge
source_revision: 421222
source_lastmod: '2026-10-25T16:11:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Martial weapons
- Flails
- Uncommon items
- Sources of Bludgeoning damage
- Necrotic set
uids:
- WPN_HUM_Flail_Myrkul_A_1
- 05ca18da-41f4-4385-b370-0f75a989e119
- WPN_SkullFlail_1
properties:
  Damage: 1d8 + 1 (2~9) + Strength modifier Bludgeoning
  Extra damage: 1d6 (1~6) Necrotic
  Details:
  - Flails
  - 'Rarity: Uncommon'
  - 'Enchantment: + 1'
  - One-Handed
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.9 kg (1.8 lb)'
  - 'Price: 65 gp'
  - UID WPN_HUM_Flail_Myrkul_A_1 UUID 05ca18da-41f4-4385-b370-0f75a989e119 Stats WPN_SkullFlail_1
---

# Myrkulite Scourge

Myrkulite Scourge is an uncommon +1 [Flail](../other/flails.md) that deals an additional 1d6 Necrotic damage on a strike.

A browning piece of brain sticks stubbornly to one of the spikes.

## Properties

- **Damage**: 1d8 + 1 (2~9) + [Strength modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Extra damage**: 1d6 (1~6) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [Flails](../other/flails.md)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - One-Handed
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.9 kg (1.8 lb)
  - Price: 65 gp
  - UID `WPN_HUM_Flail_Myrkul_A_1` UUID `05ca18da-41f4-4385-b370-0f75a989e119` Stats `WPN_SkullFlail_1`

### Special

**The holder of this item gains:**

*Main Hand Only*

- **[Tenacity](../../features/passive/tenacity.md)**: When you miss a melee attack, you deal [Strength](../../core-rules/abilities/strength.md) [Modifier](../../core-rules/abilities.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage (minimum of 1) anyway.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Concussive Smash](../../features/actions/concussive-smash.md) (Action)**: Hit an enemy with all your might to deal damage and possibly [Daze](../../conditions/dazed.md) them. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Weakening Strike](../../features/actions/weakening-strike.md) (Action)**: Target an enemy's hands with a non-lethal attack and possibly inflict [Weak Grip](https://bg3.wiki/wiki/Weak_Grip_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

## Where to find

- [Moonrise Towers](../../locations/moonrise-towers.md) X: -162 Y: -203: Carried by [Radija](https://bg3.wiki/wiki/Radija) on the [first floor](../../locations/moonrise-towers.md)
- [Moonrise Towers Rooftop](https://bg3.wiki/wiki/Moonrise_Towers_Rooftop) X: -146 Y: -213: Carried by [Susdera](https://bg3.wiki/wiki/Susdera) on the [rooftop](https://bg3.wiki/wiki/Moonrise_Towers_Rooftop)
- [Mind Flayer Colony](../../locations/mind-flayer-colony.md) X: 727 Y: 41: Carried by [Kressa Bonedaughter](https://bg3.wiki/wiki/Kressa_Bonedaughter) in the [barracks](../../locations/mind-flayer-colony.md)
- [Moonrise Towers Prison](https://bg3.wiki/wiki/Moonrise_Towers_Prison) X: 597 Y: -655: Carried by [Sarabayle](https://bg3.wiki/wiki/Sarabayle) after [confronting Ketheric Thorm](https://bg3.wiki/wiki/Infiltrate_Moonrise_Towers#Confronting_Ketheric)
- [Moonrise Towers Prison](https://bg3.wiki/wiki/Moonrise_Towers_Prison) X: 596 Y: -651: Carried by [Willinx Jindlebee](https://bg3.wiki/wiki/Willinx_Jindlebee) after [confronting Ketheric Thorm](https://bg3.wiki/wiki/Infiltrate_Moonrise_Towers#Confronting_Ketheric)

## Notes

*Notes included from [Tenacity](../../features/passive/tenacity.md):*

- If a [weapon action](https://bg3.wiki/wiki/Weapon_action) misses, using Tenacity does not trigger its effects.
- As Tenacity deals weapon damage even if an attack misses, it can trigger many on-hit effects from equipment. For example, from the [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power), the [Callous Glow Ring](../rings/callous-glow-ring.md), [weapon coatings](../../items/consumables/coatings.md), or any infusion from the [Ring of Elemental Infusion](../rings/ring-of-elemental-infusion.md).

## Bugs

- When dual-wielding a flail or morningstar with a non-Tenacity weapon using the [Dual Wielder](../../features/passive/dual-wielder.md) feat, Tenacity can be triggered by missing an attack with the non-Tenacity weapon, dealing [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage regardless of the weapon used.
  - Some non-Tenacity weapons can trigger their on-hit effects via Tenacity as well, such as the [Ritual Dagger](ritual-dagger.md) and [Loviatar's Scourge](loviatars-scourge.md).

*Bugs included from [Tenacity](../../features/passive/tenacity.md):*

- As [Horde Breaker (Melee)](https://bg3.wiki/wiki/Horde_Breaker_(Melee)) rolls invisible, zero-damage weapon attacks against all enemies in the Horde Breaker area of effect, Tenacity can be prompted to trigger against them even if the first attack hits. It is therefore possible to score 2 hits in one attack: the full attack against the original Horde Breaker target and a Tenacity hit against another target.
