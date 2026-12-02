---
id: sneak-attack-ranged
title_en: Sneak Attack (Ranged)
section: features/actions
source_url: https://bg3.wiki/wiki/Sneak_Attack_(Ranged)
source_revision: 427111
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Actions
uids:
- Projectile_SneakAttack
- Interrupt_SneakAttack
- Interrupt_SneakAttack_Critical
properties:
  Cost: Action
  'Damage: 1~6': Normal weapon damage + 1d6 Weapon
  Details:
  - 'Range: Normal weapon range'
  - 'Recharge: Per turn'
---

# Sneak Attack (Ranged)

> This article is about the ranged version of the attack. For the melee version, see [Sneak Attack (Melee)](https://bg3.wiki/wiki/Sneak_Attack_(Melee)). For other uses, see [Sneak Attack (disambiguation)](https://bg3.wiki/wiki/Sneak_Attack_(disambiguation)).

**Sneak Attack (Ranged)** is a [rogue](https://bg3.wiki/wiki/Rogue) weapon action and reaction. This ability allows the rogue to exploit an enemy's distraction and deal extra damage to their vulnerable spots with ranged weapons.

## Description

Deal an extra 1d6 damage to a foe you have [Advantage](https://bg3.wiki/wiki/Advantage) against.

You can also use Sneak Attack if you have an ally within 1.5 m (5 ft) of the target and you don't have [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 1~6**: Normal weapon damage+ 1d6 [Weapon](https://bg3.wiki/wiki/Weapon)
- **Details**
  - Range: Normal weapon range
  - Recharge: Per turn

## At higher levels

For every 2 [rogue](https://bg3.wiki/wiki/Rogue) levels above 1, Sneak Attack deals an additional 1d6 [Physical](https://bg3.wiki/wiki/Physical) damage, up to 6d6 at level 11:

- 2d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 3
- 3d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 5
- 4d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 7
- 5d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 9
- 6d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 11

## Technical details

UID

`Projectile_SneakAttack`

Spell flags

CannotTargetItems, CannotTargetTerrain, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Reaction: Sneak Attack (reaction)

[Sneak Attack](https://bg3.wiki/wiki/Sneak_Attack_(reaction))

Deal extra damage to a foe you have [Advantage](https://bg3.wiki/wiki/Advantage) against.

You can also Sneak Attack targets [Threatened](https://bg3.wiki/wiki/Threatened_(Condition)) by adjacent allies provided you aren't attacking with [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

- Recharge: Per turn
- UID `Interrupt_SneakAttack`

## Reaction: Sneak Attack (Critical Hit)

[Sneak Attack (Critical Hit)](https://bg3.wiki/wiki/Sneak_Attack_(Critical_Hit))

Deal extra damage to a foe you have [Advantage](https://bg3.wiki/wiki/Advantage) against.

You can also Sneak Attack targets [Threatened](https://bg3.wiki/wiki/Threatened_(Condition)) by adjacent allies provided you aren't attacking with [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

- Recharge: Per turn
- UID `Interrupt_SneakAttack_Critical`

## How to learn

Classes:

- Class level 1: [Rogue](https://bg3.wiki/wiki/Rogue)

## Notes

- Sneak Attack can either be used directly through this action, or triggered after landing any other ranged weapon attack as a post-strike reaction. This reaction is configured through the [reaction tab](https://bg3.wiki/wiki/Actions#Reactions), but it does not cost a [Reaction](https://bg3.wiki/wiki/Resources#Reaction) resource.
- If Sneak Attack is applied to a triggering attack via the reaction system, it is treated as a [damage rider source](https://bg3.wiki/wiki/Damage_rider_source) (Tactician and lower difficulties only).
- A Sneak Attack triggered from an off-hand attack uses the damage type of the main hand ranged weapon instead. For example, equipping [Ne'er Misser](https://bg3.wiki/wiki/Ne%27er_Misser) in the main hand causes an offhand Sneak Attack to deal [Force](https://bg3.wiki/wiki/Force) damage.
  - This also applies to a Sneak Attack triggered by a thrown finesse weapon.
- This action does not automatically trigger an off-hand attack when dual wielding [Hand Crossbows](https://bg3.wiki/wiki/Hand_Crossbows).
