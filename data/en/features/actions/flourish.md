---
id: flourish
title_en: Flourish
section: features/actions
source_url: https://bg3.wiki/wiki/Flourish
source_revision: 373786
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Dexterity saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Bonus actions
- Sources of Bludgeoning damage
uids:
- Target_OpeningAttack
properties:
  Cost: Bonus Action
  'Damage: 1~4': 1d4 Bludgeoning (Non-lethal)
  Details:
  - Melee Weapon Attack Roll
  - DEX Save (Weapon action DC)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Flourish

**Flourish** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) available to characters [proficient](../../core-rules/proficiency.md) in and wielding a [rapier](../../equipment/other/rapiers.md), [scimitar](../../equipment/other/scimitars.md), or [shortsword](../../equipment/other/shortswords.md) in their main hand.

## Description

Feint an attack to possibly throw your opponent [Off Balance](../../conditions/off-balance.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~4**: 1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) (Non-lethal)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_OpeningAttack`

Spell flags

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Off Balance

**[Off Balance](../../conditions/off-balance.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- The affected entity has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Ability Checks](../../core-rules/abilities.md), and [Attack Rolls](../../core-rules/attacks.md) against the entity have [Advantage](../../core-rules/advantage.md).
- Removed by taking damage or when [Helped](help.md).

## How to learn

Granted by wielding the following weapon types with [proficiency](../../core-rules/proficiency.md):

- [Rapiers](../../equipment/other/rapiers.md)
- [Scimitars](../../equipment/other/scimitars.md)
- [Shortswords](../../equipment/other/shortswords.md)

## Notes

- The damage dealt is [non-lethal](https://bg3.wiki/wiki/Toggle_Non-Lethal_Attacks) and will knock out, rather than kill, targets reduced to 0 hit points.
