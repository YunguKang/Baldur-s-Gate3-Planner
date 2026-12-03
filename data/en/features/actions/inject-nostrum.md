---
id: inject-nostrum
title_en: Inject Nostrum
section: features/actions
source_url: https://bg3.wiki/wiki/Inject_Nostrum
source_revision: 437885
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Piercing damage
- Sources of Necrotic damage
uids:
- Target_MAG_WeaponAction_Syringe
properties:
  Cost: Action
  'Damage: 1~6 + modifiers': Normal weapon damage + Proficiency bonus Piercing + 1d6 Necrotic
  Details:
  - Melee Weapon Attack Roll
  - DEX Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Inject Nostrum

**Inject Nostrum** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Syringe (+1)](../../equipment/weapons/syringe-plus-1.md) that deals additional necrotic damage, and possibly [poisons](../../conditions/poisoned.md) the target. It cannot be used by player characters, even with the weapon equipped.

## Description

Inject an enemy with the mysterious liquid in your syringe and possibly [Poison](../../conditions/poisoned.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Syringe`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Granted by items:

- [Syringe (+1)](../../equipment/weapons/syringe-plus-1.md)
