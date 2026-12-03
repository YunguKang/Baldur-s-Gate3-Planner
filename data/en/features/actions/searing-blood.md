---
id: searing-blood
title_en: Searing Blood
section: features/actions
source_url: https://bg3.wiki/wiki/Searing_Blood
source_revision: 373545
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Fire damage
- Sources of Piercing damage
- Bugs
uids:
- Target_MAG_WeaponAction_SearingBlood
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': Normal weapon damage + Proficiency bonus Fire + 1d6 Fire + 1d6 Piercing (To self)
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Searing Blood

**Searing Blood** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Rupturing Blade](../../equipment/weapons/rupturing-blade.md).

## Description

Cut into an enemy, dealing an extra Proficiency bonus [Fire](../../core-rules/damage-types/fire.md) and 1d6 [Fire](../../core-rules/damage-types/fire.md) damage to them, while you yourself take 1d6 [Slashing](../../core-rules/damage-types/slashing.md) damage. Additionally, the attack might cause the target to [Bleed](../../conditions/bleeding.md) and [Burn](../../conditions/burning.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Fire](../../core-rules/damage-types/fire.md)+ 1d6 [Fire](../../core-rules/damage-types/fire.md)+ 1d6 [Piercing](../../core-rules/damage-types/piercing.md) (To self)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_SearingBlood`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## Condition: Burning

**[Burning](../../conditions/burning.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage per turn.

## How to learn

Granted by items:

- [Rupturing Blade](../../equipment/weapons/rupturing-blade.md)

## Notes

- The target makes separate saving throws to avoid [Bleeding](../../conditions/bleeding.md) and [Burning](../../conditions/burning.md).
- This attack's damage modifiers function as [damage rider sources](https://bg3.wiki/wiki/Damage_rider_source), even in [Honour mode](../../core-rules/difficulty.md). Consequently, riders such as [Phalar Aluve: Shriek](phalar-aluve-shriek.md) and [Hex](../../spells/level-1/hex.md) trigger separately for the weapon's base damage, the 1d6 fire damage, and the proficiency bonus fire damage. Notably, these bonuses also apply to the 1d6 slashing damage reflected back onto the attacker.

## Bugs

- The tooltip makes no mention of applying Bleeding and Burning.
