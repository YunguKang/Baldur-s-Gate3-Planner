---
id: knock-unconscious
title_en: Knock Unconscious
section: features/actions
source_url: https://bg3.wiki/wiki/Knock_Unconscious
source_revision: 438275
source_lastmod: '2026-11-28T13:28:00Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee weapon attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_HAV_TakingIsobel_KidnapperKO
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Bludgeoning
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Isobel only'
---

# Knock Unconscious

**Knock Unconscious** is a [class action](../../core-rules/actions.md) that deals minor, non-lethal damage. [Marcus](../../creatures/marcus-falgor.md) will use it when trying to capture [Isobel](../../creatures/isobel.md).

## Description

Make a non-lethal attack against a creature.

If the attack would kill the creature, you [Knock it Out](../../conditions/knocked-out.md) instead.

Knocking companions unconscious will [Down](../../conditions/downed.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Targets: [Isobel](../../creatures/isobel.md) only

## Technical details

UID

`Target_HAV_TakingIsobel_KidnapperKO`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Knocked Out

**[Knocked Out](../../conditions/knocked-out.md)**

- The affected entity which was permanently [hostile](../../core-rules/hostile.md) before cannot [move](../../core-rules/resources.md) or take [actions](../../core-rules/resources.md), [bonus actions](../../core-rules/resources.md) or [reactions](../../core-rules/resources.md).

## How to learn

Used by creatures: [Marcus Falgor](../../creatures/marcus-falgor.md)
