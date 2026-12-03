---
id: dawnburst-strike
title_en: Dawnburst Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Dawnburst_Strike
source_revision: 394891
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Radiant damage
- Bugs
uids:
- Target_MAG_WeaponAction_FlashingDawn
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Radiant
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Dawnburst Strike

**Dawnburst Strike** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [The Sacred Star](../../equipment/weapons/the-sacred-star.md).

## Description

Deal additional [Radiant](../../core-rules/damage-types/radiant.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md). On a hit, light erupts around you in a 3 m (10 ft) area. Enemies in the light must succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or be [Blinded](../../conditions/blinded.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - AoE: 3 m (10 ft) Radius
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_FlashingDawn`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by items:

- [The Sacred Star](../../equipment/weapons/the-sacred-star.md)

## Bugs

- The description in-game notes an incorrect [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) save. It requires a weapon action save with a +2 DC bonus.
- Despite the in-game description stating only enemies in the light must save against becoming blinded, the blindness affects all creatures in the area, even allies.
  - Due to a coding error, blindness does not affect the original target of the attack.
- The additional [Radiant](../../core-rules/damage-types/radiant.md) damage is treated as a separate [damage rider source](https://bg3.wiki/wiki/DRS) even in [Honour Mode](../../core-rules/difficulty.md).
