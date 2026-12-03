---
id: sapping-strike
title_en: Sapping Strike
section: features/actions
source_url: https://bg3.wiki/wiki/Sapping_Strike
source_revision: 339442
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Psychic damage
uids:
- Target_LOW_GithyankiProdigy_MentalImage_PsychicPunch
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Psychic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Sapping Strike

**Sapping Strike** is a class action used by [Ptaris' Mental Images](../../creatures/ptaris-mental-image.md) that allows them to sap the minds of their targets. Any ability scores stolen with this action are restored after the images are defeated.

## Description

Strike a foe and create a magical effigy that steal 2 points of [Charisma](../../core-rules/abilities/charisma.md), [Intelligence](../../core-rules/abilities/intelligence.md), and [Wisdom](../../core-rules/abilities/wisdom.md) from the target.

Destroying a mental effigy restores the ability points.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Psychic](../../core-rules/damage-types/psychic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_LOW_GithyankiProdigy_MentalImage_PsychicPunch`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Psionic Drain

**[Psionic Drain](../../conditions/psionic-drain.md)**

- Your Intelligence, Wisdom, and Charisma [scores](../../core-rules/abilities.md) are reduced by 2 while Ptaris drains your mind to form a Mental Image. If any ability score reaches 0, you die. Destroying the Mental Image releases the psionic energy and ends this effect.

## How to learn

Used by creatures: [Ptaris' Mental Image](../../creatures/ptaris-mental-image.md)
