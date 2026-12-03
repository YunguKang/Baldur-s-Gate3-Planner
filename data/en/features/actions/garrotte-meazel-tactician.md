---
id: garrotte-meazel-tactician
title_en: Garrotte (Meazel, tactician)
section: features/actions
source_url: https://bg3.wiki/wiki/Garrotte_(Meazel,_tactician)
source_revision: 418806
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Garrote_Meazel_Hardcore
properties:
  Cost: Action
  'Damage: 3~18': 3d6 Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Garrotte (Meazel, tactician)

> This article is about the action used by meazels in Tactician difficulty and above. For the weaker version used in Balanced difficulty, see [Garrotte (Meazel)](garrotte-meazel.md). For other uses, see [Garrotte (disambiguation)](../../disambiguation/garrotte-disambiguation.md).

Garrotte is a class action used by [meazels](../../races/meazel.md) in [Tactician](../../core-rules/difficulty.md) difficulty and above which violently restrains and silences its target. Compared with the [Balanced difficulty version](garrotte-meazel.md), this action has an additional restraining effect.

## Description

Wrap a shadow rope around a creature's throat, [Garrotting](../../conditions/garrotted.md) and [Restraining](../../conditions/garrotted-restrained.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18**: 3d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Garrote_Meazel_Hardcore`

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

## Condition: Garrotted: Restrained

**[Garrotted: Restrained](../../conditions/garrotted-restrained.md)**

Duration: 10 turns

- Cannot move. [Attack Rolls](../../core-rules/attacks.md) against the affected entity have [Advantage](../../core-rules/advantage.md), while the entity's [Attack Rolls](../../core-rules/attacks.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md)

## How to learn

Used by creatures: [Meazel](../../races/meazel.md)
