---
id: phalar-aluve-sing
title_en: 'Phalar Aluve: Sing'
section: features/actions
source_url: https://bg3.wiki/wiki/Phalar_Aluve:_Sing
source_revision: 447848
source_lastmod: '2026-11-28T13:27:20Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_MAG_Harpers_SingingSword_Sing
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Targets: All allies in range, but not the wielder'
  - 'Recharge: Short rest'
  - 'Duration: 5 turns'
---

# Phalar Aluve: Sing

**Phalar Aluve: Sing** is a class action granted by [Phalar Aluve](../../equipment/weapons/phalar-aluve.md). It is a variant of [Phalar Aluve: Melody](phalar-aluve-melody.md). The sword boosts your allies' mental defences and gives them a bonus to their [Attack Rolls](../../core-rules/attacks.md).

## Description

The sword sings a melody. All allies within 6 m (20 ft) of range have a 1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

The sword will stop singing if unequipped.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - AoE: 6 m (20 ft) Radius
  - Targets: All allies in range, but not the wielder
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: 5 turns

## Technical details

UID

`Shout_MAG_Harpers_SingingSword_Sing`

Spell flags

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Singing Sword: Singing

**[Singing Sword: Singing](../../conditions/singing-sword-singing.md)**

Duration: 5 turns

- All allies within 6 m (20 ft) of range have 1d4 bonus to [Attack Rolls](../../core-rules/attacks.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by items:

- [Phalar Aluve](../../equipment/weapons/phalar-aluve.md)

This spell is a variation of:<br>[Phalar Aluve: Melody](phalar-aluve-melody.md)

## Notes

- The condition *Singing Sword: Singing* is applied to the wielder of Phalar Aluve. This does not grant the wielder the bonuses to attack rolls and saving throws.
- The condition *Singing Sword: Song* is applied to allies, but not the wielder of Phalar Aluve.

## Bugs

- The in-game tooltip specifies that the bonus to saving throws applies to Charisma, Wisdom, or Intelligence varieties, but this is not true; the bonus applies to *all* saving throws, including [death saving throws](../../core-rules/death-saving-throw.md).
