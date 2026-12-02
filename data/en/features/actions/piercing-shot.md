---
id: piercing-shot
title_en: Piercing Shot
section: features/actions
source_url: https://bg3.wiki/wiki/Piercing_Shot
source_revision: 421804
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Ranged weapon attacks
- Actions
- Bugs
uids:
- Projectile_PiercingShot
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Ranged Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Piercing Shot

> Not to be confused with [Arcane Shot: Piercing Arrow](https://bg3.wiki/wiki/Arcane_Shot:_Piercing_Arrow)

**Piercing Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](https://bg3.wiki/wiki/Proficient) in and wielding a [hand crossbow](https://bg3.wiki/wiki/Hand_Crossbows), [heavy crossbow](https://bg3.wiki/wiki/Heavy_Crossbows), or [light crossbow](https://bg3.wiki/wiki/Light_Crossbows) in their main hand.

## Description

Deal regular damage and possibly inflict [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds) which cause extra damage on attacks.

[Undead](https://bg3.wiki/wiki/Undead) and [constructs](https://bg3.wiki/wiki/Constructs) can't receive Gaping Wounds.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Weapon [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](https://bg3.wiki/wiki/Short_rest)
  - Must be [proficient](https://bg3.wiki/wiki/Proficient) with weapon

## Technical details

UID

`Projectile_PiercingShot`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Gaping Wounds

**[Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Weapon action DC](https://bg3.wiki/wiki/Dice_rolls#Weapon_action_DC) + 2)

- Successful attacks against the creature deal an additional 2 [Piercing](https://bg3.wiki/wiki/Piercing) damage.
- Removed by healing.

## How to learn

Granted by wielding the following weapon types with [proficiency](https://bg3.wiki/wiki/Proficiency):

- [Hand Crossbows](https://bg3.wiki/wiki/Hand_Crossbows)
- [Heavy Crossbows](https://bg3.wiki/wiki/Heavy_Crossbows)
- [Light Crossbows](https://bg3.wiki/wiki/Light_Crossbows)

## Notes

- Two saving throw rolls are displayed in the combat log upon hitting a target, with only one being relevant depending on if the attacker has [Crossbow Expert: Wounding](https://bg3.wiki/wiki/Crossbow_Expert:_Wounding) or not.*[See: Bugs]*
  - The first saving throw only matters *without* Crossbow Expert: Wounding; targets that fail it are inflicted with the [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds) condition for 2 turns.
  - The second saving throw only matters *with* Crossbow Expert: Wounding; targets that fail it are inflicted with the Gaping Wounds condition for 4 turns.

## Bugs

- Due to a bug in reaction processing, if the target's failure on this ability's saving throws is caused by a reaction such as [Bend Luck](https://bg3.wiki/wiki/Bend_Luck), [Cosmic Omen of Woe: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw), [Cutting Words](https://bg3.wiki/wiki/Cutting_Words), or [Portent](https://bg3.wiki/wiki/Portent), the normal restrictions around the [Crossbow Expert: Wounding](https://bg3.wiki/wiki/Crossbow_Expert:_Wounding) passive are bypassed, resulting in two chances to apply [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds).
  - For an attacker without the passive, a reaction-forced failure on the second saving throw applies the 4-turn Gaping Wounds effect.
  - For an attacker with the passive, a reaction-forced failure on the first saving throw applies the 2-turn Gaping Wounds effect, which can still become a 4-turn effect if the target also fails the second saving throw.
  - When the prompt to alter the saving throw is offered, there is no indication of whether it is the first or the second saving throw.
