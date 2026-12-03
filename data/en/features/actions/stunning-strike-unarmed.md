---
id: stunning-strike-unarmed
title_en: Stunning Strike (Unarmed)
section: features/actions
source_url: https://bg3.wiki/wiki/Stunning_Strike_(Unarmed)
source_revision: 439573
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions which use weapon action DC
- Melee unarmed attacks
- Actions
- Ki actions
- Sources of Bludgeoning damage
uids:
- Target_StunningStrike_Unarmed
properties:
  Cost: Action
  Cost on hit: Ki Point
  Damage: Unarmed Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Weapon action DC)
  - 'Range: Normal weapon range'
---

# Stunning Strike (Unarmed)

> This article is about the version of the attack made without a weapon. For the version used with a melee weapon, see [Stunning Strike (Melee)](stunning-strike-melee.md).

**Stunning Strike (Unarmed)** is a [Monk](../../classes/monk.md) weapon action. It allows a monk to attempt to stun a target with an unarmed strike.

## Description

Spend a [Ki Point](../other/ki-point.md) to deal normal unarmed damage and possibly [Stun](../../conditions/stunned.md) the target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Cost on hit**: [Ki Point](../other/ki-point.md)
- **Damage**: Unarmed [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))
  - Range: Normal weapon range

## Technical details

UID

`Target_StunningStrike_Unarmed`

Spell flags

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Weapon action DC](../../core-rules/dice-rolls.md))

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Classes:

- Class level 5: [Monk](../../classes/monk.md)

Used by creatures: [Orpheus](../../creatures/orpheus.md)

## Notes

- The [Saving Throw](../../core-rules/saving-throws.md) for this attack is rolled against the attacker's [weapon action DC](../../core-rules/dice-rolls.md) given by:

- Weapon action DC = 8 + [Proficiency Bonus](../../core-rules/proficiency.md) + [Strength](../../core-rules/abilities/strength.md) or [Dexterity](../../core-rules/abilities/dexterity.md) modifier

- The DC in the tooltip incorrectly shows the [Spellcasting DC](../../core-rules/dice-rolls.md) which is determined by the [Wisdom](../../core-rules/abilities/wisdom.md) modifier instead.
- The range of this action is based on your equipped melee weapon. With an [Extra Reach](../../equipment/weapon-properties/extra-reach.md) weapon, the range of the punch is extended to 2.5 m (8 ft).
