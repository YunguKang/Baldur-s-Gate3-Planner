---
id: fabricated-arbalest
title_en: Fabricated Arbalest
section: equipment/weapons
source_url: https://bg3.wiki/wiki/Fabricated_Arbalest
source_revision: 418353
source_lastmod: '2026-11-26T18:19:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Equipment
- Weapons
- Ranged weapons
- Martial weapons
- Heavy Crossbows
- Very rare items
- Sources of Piercing damage
- Sources of Radiant damage
- Luminous set
uids:
- MAG_Gortash_HeavyCrossbow
- 45d888b5-e002-4bb8-85d7-6df569aceaa4
- MAG_Gortash_HeavyCrossbow
properties:
  Damage: 1d10 + 2 (3~12) + Dexterity modifier Piercing
  Details:
  - Heavy Crossbows
  - 'Rarity: Very rare'
  - 'Enchantment: + 2'
  - Two-Handed
  - 'Range: 18 m (60 ft)'
  - 'Weight: 8.1 kg (16.2 lb)'
  - 'Price: 960 gp'
  - UID MAG_Gortash_HeavyCrossbow UUID 45d888b5-e002-4bb8-85d7-6df569aceaa4 Stats MAG_Gortash_HeavyCrossbow
---

# Fabricated Arbalest

Fabricated Arbalest is a very rare +2 [Heavy Crossbow](../other/heavy-crossbows.md) that grants the wielder the [Dazzling Ray](../../features/actions/dazzling-ray.md) and [Illuminating Shot](../../features/actions/illuminating-shot.md) weapon actions.

A perfect system must be ruled by a keen eye - and any error foolish enough to rear its head afore the eye must be quickly, precisely, and totally eliminated. This crossbow can help with that.

## Properties

- **Damage**: 1d10 + 2 (3~12) + [Dexterity modifier](../../core-rules/damage.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Heavy Crossbows](../other/heavy-crossbows.md)
  - Rarity: Very rare
  - Enchantment: **+ 2**
  - [Two-Handed](../weapon-properties/two-handed.md)
  - Range: 18 m (60 ft)
  - Weight: 8.1 kg (16.2 lb)
  - Price: 960 gp
  - UID `MAG_Gortash_HeavyCrossbow` UUID `45d888b5-e002-4bb8-85d7-6df569aceaa4` Stats `MAG_Gortash_HeavyCrossbow`

### Weapon actions

*If you have [proficiency](../../core-rules/proficiency.md), equip in **main hand** to gain:*

- **[Piercing Shot](../../features/actions/piercing-shot.md) (Action)**: Deal regular damage and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds_(Condition)) which cause extra damage on attacks. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Brace (Ranged)](../../features/actions/brace-ranged.md) (Movement Speed)**: Spend 6 m (20 ft) of your [movement](../../core-rules/resources.md). For the rest of your turn, roll ranged damage twice and use the highest result. (Recharge: [Short rest](../../core-rules/resting.md).)

### Special weapon actions

This weapon also grants the following:

- **[Dazzling Ray](../../features/actions/dazzling-ray.md) (Action)**: Unleash a beam of brilliant light that [Blinds](../../conditions/blinded.md) all creatures in its path. (Recharge: [Short rest](../../core-rules/resting.md).)

- **[Illuminating Shot](../../features/actions/illuminating-shot.md) (Bonus Action)**: Fire a shimmering bolt that inflicts 1 turn of [Radiating Orb](../../conditions/radiating-orb.md) upon the target.

## Where to find

- [Wyrm's Rock Fortress](../../locations/wyrms-rock-fortress.md) X: -26 Y: 211: Carried by [Enver Gortash](../../creatures/enver-gortash.md)

## Notes

- [Enver Gortash](../../creatures/enver-gortash.md) is in the audience hall during the coronation and moves to his personal quarters on top of the fortress afterwards.

*Notes included from [Dazzling Ray](../../features/actions/dazzling-ray.md):*

- Dazzling Ray uses the wielder's [spell save DC](../../core-rules/dice-rolls.md) rather than their [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC) and does not involve an attack roll. Consequently, it does not count as an attack for [Extra Attack](../../features/passive/extra-attack.md).
- Dazzling Ray uses concentration similar to other spells that can be recast like [Sunbeam](../../spells/level-6/sunbeam.md).
- While concentrating, the wielder gains a separate weapon action called [Recast Dazzling Ray](../../features/actions/recast-dazzling-ray.md).
  - Recast Dazzling Ray only becomes available when the initial cast of Dazzling Ray strikes a target.
  - When casting Recast Dazzling Ray, the wielder makes a hidden [DC](../../core-rules/dice-rolls.md) 14 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to avoid being [Burned](../../conditions/burning.md) for 2 turns.
  - When the wielder is burned, they immediately take 1d4 [Fire](../../core-rules/damage-types/fire.md) which may break their concentration on Dazzling Ray.

## Bugs

*Bugs included from [Illuminating Shot](../../features/actions/illuminating-shot.md):*

- The damage dealt is fixed to 1d4 [Piercing](../../core-rules/damage-types/piercing.md) and does not benefit from most damage bonuses that would otherwise affect normal attacks.
  - This includes [Sharpshooter: All In](../../features/passive/sharpshooter-all-in.md), which applies the accuracy penalty *without* adding the damage bonus.
