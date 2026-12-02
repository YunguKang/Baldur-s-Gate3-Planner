---
id: devour-intellect
title_en: Devour Intellect
section: features/actions
source_url: https://bg3.wiki/wiki/Devour_Intellect
source_revision: 287395
source_lastmod: '2026-11-28T13:23:43Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Intelligence saving throws
- Actions
- Sources of Psychic damage
uids:
- Target_DevourIntellect
- Target_DevourIntellect_US
properties:
  Cost: Action
  'Damage: 2~20': 2d10 Psychic (If target has less than 4 INT)
  Details:
  - INT Save (DC 12)
  - 'Melee: 1.5 m (5 ft)'
---

# Devour Intellect

**Devour Intellect** is an [Intellect Devourer](../../creatures/intellect-devourer.md) action that lets them consume the mind of their enemies.

## Description

Consume a creature's mind. If its [Intelligence](../../core-rules/abilities/intelligence.md) is below 4, it takes damage and is [Stunned](../../conditions/stunned.md). Otherwise, its Intelligence is reduced by 3.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~20**: 2d10 [Psychic](../../core-rules/damage-types/psychic.md) (If target has less than 4 INT)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_DevourIntellect`

Version used by Intellect Devourer enemies with DC fixed at 12

`Target_DevourIntellect_US`

Version used by Us with using SourceSpellDC()

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

## Condition: Devoured Intellect

**[Devoured Intellect](../../conditions/devoured-intellect.md)**

Duration: 3 turns

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- [Intelligence](../../core-rules/abilities/intelligence.md) has been reduced by 1 per turn.

## Condition: Stunned

**[Stunned](../../conditions/stunned.md)**

Duration: 1 turn

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)

- Affected creatures cannot move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Affected creatures automatically fail [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by [Freedom of Movement](../../spells/level-4/freedom-of-movement.md), [Greater Restoration](../../spells/level-5/greater-restoration.md), [Unshackling Strike](unshackling-strike.md).
- Attack Rolls against affected creatures have [Advantage](../../core-rules/advantage.md).
- Breaks [Concentration](../../core-rules/concentration.md) of target when applied

## How to learn

Used by creatures: [Intellect Devourer](../../creatures/intellect-devourer.md) and [Us](../../creatures/us.md)

## Notes

- When used by normal Intellect Devourers, the DC is fixed at 12. For [Us](../../creatures/us.md), it uses [spell save DC](../../core-rules/dice-rolls.md) which is normally 11, but reduced to 9 if Us is [Lobotomised](https://bg3.wiki/wiki/Lobotomised).
- The duration and effect of subsequent applications of [Devoured Intellect](../../conditions/devoured-intellect.md) stack, though cannot reduce Intelligence below 2.
- This ability was available to [Aberrant Shape](https://bg3.wiki/wiki/Aberrant_Shape) [Druids](../../classes/druid.md) in [Early Access](../../meta/early-access.md).
  - In Early Access it reduced INT greater than 4 by 11, did no damage, and did not cause the Devoured Intellect condition.
