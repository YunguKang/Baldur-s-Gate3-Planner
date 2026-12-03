---
id: garrotte
title_en: Garrotte
section: features/actions
source_url: https://bg3.wiki/wiki/Garrotte
source_revision: 418804
source_lastmod: '2026-11-28T13:27:19Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Sources of Bludgeoning damage
uids:
- Target_MAG_Bhaalist_Garrote
properties:
  Cost: Action
  'Damage: 1~10': 1d10 Bludgeoning
  Details:
  - STR Save (DC 14)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
  - Concentration
---

# Garrotte

> This article is about the action granted by the Bhaalist Gloves. For other uses, see [Garrotte (disambiguation)](../../disambiguation/garrotte-disambiguation.md).

**Garrotte** is an action granted by [Bhaalist Gloves](../../equipment/handwear/bhaalist-gloves.md) that allows the user to wrap a rope around a target humanoid's throat, dealing damage and silencing it.

## Description

Wraps a shadow rope around a [Humanoid](../../races/humanoid.md) creature's throat to start [Garrotting](../../conditions/garrotted.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~10**: 1d10 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - Melee: 1.5 m (5 ft)
  - Recharge: [Short rest](../../core-rules/resting.md)
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_MAG_Bhaalist_Garrote`

Spell flags

[IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Garrotted

**[Garrotted](../../conditions/garrotted.md)**

Duration: 3 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Affected entity is being strangled by a garrotte. It is [Silenced](../../conditions/silenced.md) and takes 3d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage per turn.
- Both the entity and the garrotter can't move until the condition ends.
- If the entity and the garrotter are forcibly moved more than 5 m (17 ft) apart, this condition ends.

## How to learn

Granted by items:

- [Bhaalist Gloves](../../equipment/handwear/bhaalist-gloves.md)
