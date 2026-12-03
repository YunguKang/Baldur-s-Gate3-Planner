---
id: soulbreaker
title_en: Soulbreaker
section: features/actions
source_url: https://bg3.wiki/wiki/Soulbreaker
source_revision: 402407
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee weapon attacks
- Actions
- Sources of Psychic damage
- Bugs
uids:
- Target_MAG_WeaponAction_Mindcrush
properties:
  Cost: Action
  Damage: Normal weapon damage + Proficiency bonus Psychic
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Weapon action DC + 2)
  - 'Range: Normal weapon range'
  - 'Recharge: Short rest'
  - Must be proficient with weapon
---

# Soulbreaker

**Soulbreaker** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Soulbreaker Greatsword](../../equipment/weapons/soulbreaker-greatsword.md) and [Silver Sword of the Astral Plane](../../equipment/weapons/silver-sword-of-the-astral-plane.md).

## Description

Rend the enemy's body and soul, dealing additional [Psychic](../../core-rules/damage-types/psychic.md) damage equal to your [proficiency bonus](../../core-rules/proficiency.md), and possibly [Stun](../../conditions/stunned.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage**: Normal weapon damage+ [Proficiency bonus](../../core-rules/proficiency.md) [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)
  - Range: Normal weapon range
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Must be [proficient](../../core-rules/proficiency.md) with weapon

## Technical details

UID

`Target_MAG_WeaponAction_Mindcrush`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Granted by items:

- [Soulbreaker Greatsword](../../equipment/weapons/soulbreaker-greatsword.md)
- [Silver Sword of the Astral Plane](../../equipment/weapons/silver-sword-of-the-astral-plane.md)

## Bugs

- The additional [Psychic](../../core-rules/damage-types/psychic.md) damage is treated as a separate [damage rider source](https://bg3.wiki/wiki/DRS) even in [Honour Mode](../../core-rules/difficulty.md).
