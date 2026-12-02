---
id: imperial-retaliation
title_en: Imperial Retaliation
section: features/passive
source_url: https://bg3.wiki/wiki/Imperial_Retaliation
source_revision: 438299
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_END_PsychicRetaliation_Passive
---

# Imperial Retaliation

**Imperial Retaliation** is a passive feature that retaliates against an attacker by stunning them.

## Description

When the wielder succeeds a [Saving Throw](../../core-rules/saving-throws.md), the foe that caused the throw needs to make an [Intelligence](../../core-rules/abilities/intelligence.md) [Saving Throw](../../core-rules/saving-throws.md) or be [Stunned](../../conditions/stunned.md) for 1 turn.

## Technical details

UID

`MAG_END_PsychicRetaliation_Passive`

Stats functor context: `OnAttacked`

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 15)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](../actions/unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Granted by the weapons:

- [Staff of the Emperor](../../equipment/weapons/staff-of-the-emperor.md)

Used by creatures:

- [The Emperor](../../creatures/the-emperor.md)

## Notes

- Though not mentioned in the description, Imperial Retaliation only applies when the wielder succeeds on a saving throw against a spell, not any other saving throws.

## Brief preview

Upon a successful [save](../../core-rules/saving-throws.md), the foe that forced the save must pass an [INT](https://bg3.wiki/wiki/INT) [save](../../core-rules/saving-throws.md) or be [Stunned](../../conditions/stunned.md) for 1 turn.
