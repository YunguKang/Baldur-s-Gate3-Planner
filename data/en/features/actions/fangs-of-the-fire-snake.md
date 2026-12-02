---
id: fangs-of-the-fire-snake
title_en: Fangs of the Fire Snake
section: features/actions
source_url: https://bg3.wiki/wiki/Fangs_of_the_Fire_Snake
source_revision: 418395
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Sources of Fire damage
- Bugs
uids:
- Projectile_FangsOfTheFireSnake
properties:
  Cost: Action + Ki Point
  'Damage: 1~10 + modifiers': Unarmed Bludgeoning + 1d10 Fire
  Details:
  - Melee Unarmed Attack Roll
  - 'Range: 6 m (20 ft)'
---

# Fangs of the Fire Snake

**Fangs of the Fire Snake** is an action that allows a [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements) monk to hit an enemy with an unarmed strike from range, dealing bonus 1d10 [Fire](https://bg3.wiki/wiki/Fire) damage and buffing subsequent attacks with 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage.

## Description

Hit foes from afar. Your next melee attacks deal an additional 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action) + [Ki Point](https://bg3.wiki/wiki/Ki_Point)
- **Damage: 1~10 + modifiers**: Unarmed [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 1d10 [Fire](https://bg3.wiki/wiki/Fire)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 6 m (20 ft)

## Technical details

UID

`Projectile_FangsOfTheFireSnake`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Fangs of the Fire Snake

**[Fangs of the Fire Snake](https://bg3.wiki/wiki/Fangs_of_the_Fire_Snake_(condition))**

Duration: 1 turn

- Affected entity's fists are flickering with flame. Its melee attacks deal an additional 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage.

## How to learn

Classes:

- Class level 3: [Way of the Four Elements](https://bg3.wiki/wiki/Way_of_the_Four_Elements)

## Notes

- This action counts as an unarmed attack, meaning that it benefits from everything that applies to unarmed strikes, most notably [Extra Attack](https://bg3.wiki/wiki/Extra_Attack). This is not true of any other Way of the Four Elements spell.

## Bugs

- Despite the description, ranged weapon attacks are also increased in damage for the duration but not any spells which are also melee attacks, such as [Touch of the Storm](https://bg3.wiki/wiki/Touch_of_the_Storm).
