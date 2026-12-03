---
id: trephination
title_en: Trephination
section: features/actions
source_url: https://bg3.wiki/wiki/Trephination
source_revision: 374365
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
- Target_MAG_WeaponAction_Trepan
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

# Trephination

**Trephination** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Trepan (+1)](../../equipment/weapons/trepan-plus-1.md) that deals additional [Necrotic](../../core-rules/damage-types/necrotic.md) damage and possibly knocks the target prone. It cannot be used by player characters, even with the weapon equipped.

## Description

Make a burr hole into an enemy's skull and possibly knock them [Prone](../../conditions/prone.md).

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

`Target_MAG_WeaponAction_Trepan`

Spell flags

IsDefaultWeaponAction, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md) + 2)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by items:

- [Trepan (+1)](../../equipment/weapons/trepan-plus-1.md)
