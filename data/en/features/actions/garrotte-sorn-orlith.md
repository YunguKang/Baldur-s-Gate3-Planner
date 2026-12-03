---
id: garrotte-sorn-orlith
title_en: Garrotte (Sorn Orlith)
section: features/actions
source_url: https://bg3.wiki/wiki/Garrotte_(Sorn_Orlith)
source_revision: 418807
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_WYR_SharessCaress_DapperDrow_Garrote
properties:
  Cost: Action
  'Damage: 1~6': 1d6 Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Garrotte (Sorn Orlith)

> This article is about the action used by Sorn Orlith. For other uses, see [Garrotte (disambiguation)](../../disambiguation/garrotte-disambiguation.md).

Garrotte is a class action used by [Sorn Orlith](../../creatures/sorn-orlith.md).

## Description

Wrap a rope around a creature's throat to start Garrotting it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 1~6**: 1d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_WYR_SharessCaress_DapperDrow_Garrote`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Garrotted

**[Garrotted](../../conditions/garrotted.md)**

Duration: 10 turns

- Affected entity is being strangled by a garrotte. It is [Silenced](../../conditions/silenced.md) and takes 3d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage per turn.
- Both the entity and the garrotter can't move until the condition ends.
- If the entity and the garrotter are forcibly moved more than 5 m (17 ft) apart, this condition ends.

## How to learn

Used by creatures: [Sorn Orlith](../../creatures/sorn-orlith.md)
