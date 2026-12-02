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

**Devour Intellect** is an [Intellect Devourer](https://bg3.wiki/wiki/Intellect_Devourer) action that lets them consume the mind of their enemies.

## Description

Consume a creature's mind. If its [Intelligence](https://bg3.wiki/wiki/Intelligence) is below 4, it takes damage and is [Stunned](https://bg3.wiki/wiki/Stunned). Otherwise, its Intelligence is reduced by 3.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~20**: 2d10 [Psychic](https://bg3.wiki/wiki/Psychic) (If target has less than 4 INT)
- **Details**
  - [INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12)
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

**[Devoured Intellect](https://bg3.wiki/wiki/Devoured_Intellect)**

Duration: 3 turns

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12)

- [Intelligence](https://bg3.wiki/wiki/Intelligence) has been reduced by 1 per turn.

## Condition: Stunned

**[Stunned](https://bg3.wiki/wiki/Stunned)**

Duration: 1 turn

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12)

- Affected creatures cannot move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction).
- Affected creatures automatically fail [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by [Freedom of Movement](https://bg3.wiki/wiki/Freedom_of_Movement), [Greater Restoration](https://bg3.wiki/wiki/Greater_Restoration), [Unshackling Strike](https://bg3.wiki/wiki/Unshackling_Strike).
- Attack Rolls against affected creatures have [Advantage](https://bg3.wiki/wiki/Advantage).
- Breaks [Concentration](https://bg3.wiki/wiki/Concentration) of target when applied

## How to learn

Used by creatures: [Intellect Devourer](https://bg3.wiki/wiki/Intellect_Devourer) and [Us](https://bg3.wiki/wiki/Us)

## Notes

- When used by normal Intellect Devourers, the DC is fixed at 12. For [Us](https://bg3.wiki/wiki/Us), it uses [spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC) which is normally 11, but reduced to 9 if Us is [Lobotomised](https://bg3.wiki/wiki/Lobotomised).
- The duration and effect of subsequent applications of [Devoured Intellect](https://bg3.wiki/wiki/Devoured_Intellect) stack, though cannot reduce Intelligence below 2.
- This ability was available to [Aberrant Shape](https://bg3.wiki/wiki/Aberrant_Shape) [Druids](https://bg3.wiki/wiki/Druid) in [Early Access](https://bg3.wiki/wiki/Early_Access).
  - In Early Access it reduced INT greater than 4 by 11, did no damage, and did not cause the Devoured Intellect condition.
