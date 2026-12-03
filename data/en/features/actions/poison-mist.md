---
id: poison-mist
title_en: Poison Mist
section: features/actions
source_url: https://bg3.wiki/wiki/Poison_Mist
source_revision: 393063
source_lastmod: '2026-11-28T13:24:18Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Sources of Poison damage
uids:
- Target_MAG_WeaponAction_PoisonMist
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Poison
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Creates Area: Poison Cloud'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Poison Mist

**Poison Mist** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Argument Solver](../../equipment/weapons/argument-solver.md).

## Description

On a hit, deal extra [Poison](../../core-rules/damage-types/poison.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md) and surround the target in a [noxious cloud](../../core-rules/surfaces/poison-cloud.md) that possibly [Poisons](../../conditions/poisoned.md) those within it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Range: Normal weapon range
  - Creates Area: Poison Cloud
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_PoisonMist`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Area: Poison Cloud

**[Poison Cloud](../../core-rules/surfaces/poison-cloud.md)**Duration: 3 turnsAoE: 1.5 m (5 ft) Radius Chance to set Poisoned. Type: [Cloud](../../core-rules/areas.md) Condition: Poisoned **[Poisoned](../../conditions/poisoned.md)**Duration: 1 turn[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Granted by items:

- [Argument Solver](../../equipment/weapons/argument-solver.md)

## Notes

- Targets inside the [Poison Cloud](../../core-rules/surfaces/poison-cloud.md) created by Poison Mist roll their saving throws against your [spell save DC](../../core-rules/dice-rolls.md) rather than your [weapon action DC](https://bg3.wiki/wiki/Weapon_action_DC).
- This action is actually an AoE attack. After striking the main target, an additional attack is made against *every* creature and object within the 1.5 m (5 ft) cloud radius around that target, including allies. Additional poison clouds are then spawned for each creature and object struck this way.
