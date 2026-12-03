---
id: grand-slam
title_en: Grand Slam
section: features/actions
source_url: https://bg3.wiki/wiki/Grand_Slam
source_revision: 414020
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions which use weapon action DC
- Actions
- Sources of Thunder damage
- Bugs
- Actions that push or pull
uids:
- Target_MAG_WeaponAction_GrandSlam
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Thunder
  Details:
  - 'DEX Save (Weapon action DC + 2) (On Save: Targets still take half damage.)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Pushes: Shove distance (from AoE centre)'
  - 'Recharge: Short rest'
---

# Grand Slam

**Grand Slam** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to users of [Corpsegrinder](../../equipment/weapons/corpsegrinder.md) that deals extra damage and potentially pushes them away.

## Description

Slam your weapon into the ground, dealing additional [Thunder](../../core-rules/damage-types/thunder.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md), thunderously impacting nearby foes and possibly pushing them away.

The target can't be pushed if it is Large or Huge in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2) (On Save: Targets still take half damage.)
  - AoE: 3 m (10 ft) Radius
  - Pushes: [Shove distance](shove.md) (from AoE centre)
  - Recharge: [Short rest](../../core-rules/resting.md)

## Technical details

UID

`Target_MAG_WeaponAction_GrandSlam`

Spell flags

[CanAreaDamageEvade](../../spells/technical/canareadamageevade-spell-flag.md), IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Granted by items:

- [Corpsegrinder](../../equipment/weapons/corpsegrinder.md)

## Notes

- This action does not count as an attack for the purposes of [Extra Attack](../passive/extra-attack.md) and requires the wielder's full [Action](../../core-rules/resources.md).

## Bugs

- Since this attack does not involve an attack roll, it does not benefit from certain bonus damage sources which check the attack roll type despite listing the additional damage on the tooltip. These include:
  - [Arcane Synergy](../../conditions/arcane-synergy.md)
  - [Great Weapon Master: All In](../passive/great-weapon-master-all-in.md)
  - [Hunter's Mark](../../spells/level-1/hunters-mark.md)
  - [Wrath](../../conditions/wrath.md)
- Despite the tooltip warning, [Large](https://bg3.wiki/wiki/Large) and bigger sized targets are pushed back.
- The combat log erroneously shows the formula for [spell save DC](../../core-rules/dice-rolls.md) in the saving throw, often showing a calculation that does not add up to the final DC. The actual value is calculated using [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC).
- Creatures knocked off ledges will not receive fall damage.
