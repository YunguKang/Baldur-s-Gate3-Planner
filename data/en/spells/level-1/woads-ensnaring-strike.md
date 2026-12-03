---
id: woads-ensnaring-strike
title_en: Woad's Ensnaring Strike
section: spells/level-1
source_url: https://bg3.wiki/wiki/Woad's_Ensnaring_Strike
source_revision: 424960
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Strength saving throws
- Bonus actions
- Sources of Bludgeoning damage
- Sources of Piercing damage
uids:
- Target_MAG_EnsnaringStrike_Shield
properties:
  Cost: Bonus Action
  'Damage: 1~4': 1d4 Bludgeoning (Strength Saving Throw to negate)
  Details:
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Woad's Ensnaring Strike

> See also: [Ensnaring Strike](ensnaring-strike.md)

**Woad's Ensnaring Strike** is a [level 1 conjuration spell](../spells.md). This spell allows the wielder of [Wood Woad Shield](../../equipment/shields/wood-woad-shield.md) to bash a target with their shield and possibly [Ensnare](../../conditions/ensnared-ensnaring-strike.md) it.

## Description

Your attack summons thorny vines that possibly [Ensnare](../../conditions/ensnared-ensnaring-strike.md) your target.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 1~4**: 1d4 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) ([Strength](../../core-rules/abilities/strength.md) [Saving Throw](../../core-rules/saving-throws.md) to negate)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MAG_EnsnaringStrike_Shield`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsMelee](../technical/ismelee-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Ensnared (Ensnaring Strike)

**[Ensnared](../../conditions/ensnared-ensnaring-strike.md)**

Duration: 3 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot move and takes 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage per turn.
- [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).
- Remove when [Helped](../../features/actions/help.md).

## How to learn

Granted by items:

- [Wood Woad Shield](../../equipment/shields/wood-woad-shield.md) (Recharge: [Short rest](../../core-rules/resting.md))

## Notes

- Compared to the normal [Ensnaring Strike (Melee)](ensnaring-strike-melee.md), this spell only costs a [Bonus Action](../../core-rules/resources.md), does not require concentration, does not involve an [Attack Roll](../../core-rules/attacks.md), and only lasts 3 turns.
