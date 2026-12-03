---
id: blood-skeleton-slam
title_en: Blood Skeleton Slam
section: features/actions
source_url: https://bg3.wiki/wiki/Blood_Skeleton_Slam
source_revision: 405814
source_lastmod: '2026-11-28T13:28:07Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Damage Rider As Source
- Class actions
- Actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_Slam_BloodSkeleton
properties:
  Cost: Action
  'Damage: 2~16 + modifiers': 2d8 + Strength modifier Bludgeoning
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Blood Skeleton Slam

**Blood Skeleton Slam** is a class action used by [Bloodmarrow Skeletons](../../creatures/bloodmarrow-skeleton.md).

## Description

Slam your foes with bones adrip with blood and inflict [Bleeding](../../conditions/bleeding.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~16 + modifiers**: 2d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Slam_BloodSkeleton`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Used by creatures: [Bloodmarrow Skeleton](../../creatures/bloodmarrow-skeleton.md)

## Bugs

- Though not stated in the tooltip, this attack applies two turns of Bleeding.
