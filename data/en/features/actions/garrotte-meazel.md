---
id: garrotte-meazel
title_en: Garrotte (Meazel)
section: features/actions
source_url: https://bg3.wiki/wiki/Garrotte_(Meazel)
source_revision: 418805
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Garrote_Meazel
properties:
  Cost: Action
  'Damage: 3~18': 3d6 Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Garrotte (Meazel)

> This article is about the action used by meazels in Balanced difficulty and below. For the stronger version used n Tactician difficulty, see [Garrotte (Meazel, tactician)](garrotte-meazel-tactician.md). For other uses, see [Garrotte (disambiguation)](../../disambiguation/garrotte-disambiguation.md).

Garrotte is a class action used by [meazels](../../races/meazel.md) that violently restrains and silences its target.

## Description

Wrap a shadow rope around a creature's throat to start [Garrotting](../../conditions/garrotted.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18**: 3d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Garrote_Meazel`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Garrotted

**[Garrotted](../../conditions/garrotted.md)**

Duration: 10 turns

- Affected entity is being strangled by a garrotte. It is [Silenced](../../conditions/silenced.md) and takes 3d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage per turn.
- Both the entity and the garrotter can't move until the condition ends.
- If the entity and the garrotter are forcibly moved more than 5 m (17 ft) apart, this condition ends.

## Condition: Garrotting

**[Garrotting](../../conditions/garrotting.md)**

Duration: 10 turns

- Strangling a creature with a garrotte.
- Moving more than 5 m (17 ft) away from the creature will break the garrotte.

## How to learn

Used by creatures: [Meazel](../../races/meazel.md)
