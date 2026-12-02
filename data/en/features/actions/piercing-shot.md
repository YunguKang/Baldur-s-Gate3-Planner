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

> Not to be confused with [Arcane Shot: Piercing Arrow](arcane-shot-piercing-arrow.md)

**Piercing Shot** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [hand crossbow](../../equipment/other/hand-crossbows.md), [heavy crossbow](../../equipment/other/heavy-crossbows.md), or [light crossbow](../../equipment/other/light-crossbows.md) in their main hand.

## Description

Deal regular damage and possibly inflict [Gaping Wounds](../../conditions/gaping-wounds.md) which cause extra damage on attacks.

[Undead](../../races/undead.md) and [constructs](https://bg3.wiki/wiki/Constructs) can't receive Gaping Wounds.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage
- **Details**
  - Ranged Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Projectile_PiercingShot`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Gaping Wounds

**[Gaping Wounds](../../conditions/gaping-wounds.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Successful attacks against the creature deal an additional 2 [Piercing](../../core-rules/damage-types/piercing.md) damage.
- Removed by healing.

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Hand Crossbows](../../equipment/other/hand-crossbows.md)
- [Heavy Crossbows](../../equipment/other/heavy-crossbows.md)
- [Light Crossbows](../../equipment/other/light-crossbows.md)

## Notes

- Two saving throw rolls are displayed in the combat log upon hitting a target, with only one being relevant depending on if the attacker has [Crossbow Expert: Wounding](../passive/crossbow-expert-wounding.md) or not.*[See: Bugs]*
  - The first saving throw only matters *without* Crossbow Expert: Wounding; targets that fail it are inflicted with the [Gaping Wounds](../../conditions/gaping-wounds.md) condition for 2 turns.
  - The second saving throw only matters *with* Crossbow Expert: Wounding; targets that fail it are inflicted with the Gaping Wounds condition for 4 turns.

## Bugs

- Due to a bug in reaction processing, if the target's failure on this ability's saving throws is caused by a reaction such as [Bend Luck](bend-luck.md), [Cosmic Omen of Woe: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw), [Cutting Words](../passive/cutting-words.md), or [Portent](../passive/portent.md), the normal restrictions around the [Crossbow Expert: Wounding](../passive/crossbow-expert-wounding.md) passive are bypassed, resulting in two chances to apply [Gaping Wounds](../../conditions/gaping-wounds.md).
  - For an attacker without the passive, a reaction-forced failure on the second saving throw applies the 4-turn Gaping Wounds effect.
  - For an attacker with the passive, a reaction-forced failure on the first saving throw applies the 2-turn Gaping Wounds effect, which can still become a 4-turn effect if the target also fails the second saving throw.
  - When the prompt to alter the saving throw is offered, there is no indication of whether it is the first or the second saving throw.
