---
id: grapple-shadow-creeper
title_en: Grapple (Shadow Creeper)
section: features/actions
source_url: https://bg3.wiki/wiki/Grapple_(Shadow_Creeper)
source_revision: 443582
source_lastmod: '2026-11-28T13:28:53Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Bonus actions
uids:
- Target_Grapple_NetherTentacle
properties:
  Cost: Bonus Action
  Details:
  - Melee Unarmed Attack Roll
  - 'Range: 3 m (10 ft)'
  - 'Recharge: Per turn'
  - Concentration
---

# Grapple (Shadow Creeper)

> This article is about the grapple action used by Shadow Creepers. For other uses, see [Grapple (disambiguation)](../../disambiguation/grapple-disambiguation.md).

**Grapple** is a [class action](../../core-rules/actions.md) available to [Shadow Creepers](../../creatures/shadow-creeper.md) that restrains creatures within their reach.

## Description

Grapple a creature.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 3 m (10 ft)
  - Recharge: Per turn
  - [Concentration](../../core-rules/concentration.md)

## Technical details

UID

`Target_Grapple_NetherTentacle`

Spell flags

CannotRotate, [IsConcentration](../../spells/technical/isconcentration-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Grappled (Shadow Creeper)

**[Grappled](../../conditions/grappled-shadow-creeper.md)**

Duration: 2 turns

- Affected entity is [incapacitated](../../conditions/technical/incapacitated-status-group.md) and cannot be damaged while held within the grapple. [Help](help.md) it to free it!

## Condition: Grappling

**[Grappling](../../conditions/grappling.md)**

- Affected entity has [Grappled](../../conditions/grappled.md) another creature. Cannot move while Grappling. Interrupted by receiving damage.

## How to learn

Used by creatures: [Shadow Creeper](../../creatures/shadow-creeper.md)

## Notes

- This bonus action can only be performed after the Shadow Creeper uses its [Action](../../core-rules/resources.md).
