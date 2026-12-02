---
id: hunters-dagger
title_en: Hunter's Dagger
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Hunter's_Dagger
source_revision: 440125
source_lastmod: '2026-11-26T20:46:12Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Melee weapons
- Simple weapons
- Daggers
- Uncommon items
- Sources of Piercing damage
uids:
- MAG_TheHunters_Dagger
- e101101e-e4ba-48b6-9f82-267ca1cd84dc
- MAG_TheHunters_Dagger
properties:
  Damage: 1d4 + 1 (2~5) + Strength or Dexterity modifier Piercing
  Details:
  - Daggers
  - 'Rarity: Uncommon'
  - 'Enchantment: + 1'
  - One-Handed
  - Finesse
  - Light
  - Thrown
  - Dippable
  - 'Melee: 1.5 m (5 ft)'
  - 'Weight: 0.45 kg (0.9 lb)'
  - 'Price: 65 gp'
  - UID MAG_TheHunters_Dagger UUID e101101e-e4ba-48b6-9f82-267ca1cd84dc Stats MAG_TheHunters_Dagger
---

# Hunter's Dagger

Hunter's Dagger is an uncommon +1 [dagger](../other/daggers.md) that applies [Rupture](../../conditions/ruptured.md) to the target on a melee hit.*[See: Bugs]*

Prey often thinks it has escaped the worst of the predator's bloodthirst and fury - but there are always further torments to be meted out.

## Properties

- **Damage**: 1d4 + 1 (2~5) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Daggers](../other/daggers.md)
  - Rarity: Uncommon
  - Enchantment: **+ 1**
  - One-Handed
  - [Finesse](../weapon-properties/finesse.md)
  - [Light](../weapon-properties/light-weapon-property.md)
  - [Thrown](../weapon-properties/thrown.md)
  - [Dippable](../../features/actions/dip.md)
  - Melee: 1.5 m (5 ft)
  - Weight: 0.45 kg (0.9 lb)
  - Price: 65 gp
  - UID `MAG_TheHunters_Dagger` UUID `e101101e-e4ba-48b6-9f82-267ca1cd84dc` Stats `MAG_TheHunters_Dagger`

### Special

**The holder of this item gains:**

- **[Rupturing](../../features/passive/rupturing.md)**: On a hit, the target becomes [Ruptured](../../conditions/ruptured.md) for 3 turns.

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Flourish](../../features/actions/flourish.md) (Bonus Action)**: Feint an attack to possibly throw your opponent [Off Balance](https://bg3.wiki/wiki/Off_Balance_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Piercing Strike](../../features/actions/piercing-strike.md) (Action)**: Stab an enemy and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)). (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Lacerate](../../features/actions/lacerate.md) (Action)**: Slash at your target's vital points to make it [Bleed](../../conditions/bleeding.md). (Recharge: [Short rest](../../core-rules/resting.md).)

## Condition: Ruptured

**[Ruptured](../../conditions/ruptured.md)**

Duration: 3 turns

- Take 1d4 [Piercing](../../core-rules/damage-types/piercing.md) for each 1 m (3 ft) movement. Each time the damage is triggered, reduce the condition duration by 1.

## Where to find

- [Shattered Sanctum](../../locations/shattered-sanctum.md) X: 272 Y: -31: Sold by [Roah Moonglow](../../creatures/roah-moonglow.md), to the left beyond the sanctum entrance

## Notes

*Notes included from [Rupturing](../../features/passive/rupturing.md):*

- The Ruptured condition is applied only to weapons and weapon actions with this passive feature.
- The Ruptured condition is not applied when the weapon is [Thrown](../weapon-properties/thrown.md).
- The duration of the Ruptured condition does not stack with multiple hits. Each subsequent hit resets the duration to 3 turns.

## Bugs

- Hunter's Dagger has a chance to reappear in Roah's merchant stock whenever it resets, like non-unique equipment, and can be acquired multiple times.

*Bugs included from [Rupturing](../../features/passive/rupturing.md):*

- The in-game description says the target has a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to avoid the Ruptured effect. However, this is not true and the condition is always applied.
