---
id: life-drain
title_en: Life Drain
section: features/actions
source_url: https://bg3.wiki/wiki/Life_Drain
source_revision: 430874
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Necrotic damage
uids:
- Target_LifeDrain_Wraith
properties:
  Cost: Action
  'Damage: 2~16 + modifiers': 2d8 + Dexterity modifier Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Life Drain

> This article is about the Life Drain action used by [Wraiths](../../races/wraith.md). For the spell used by [Dark Justiciars](../../races/dark-justiciar.md), see [Life Drain (Dark Justiciar)](../../spells/level-4/life-drain-dark-justiciar.md).

**Life Drain** is a class action available to [Wraiths](../../races/wraith.md). It deals 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage and reduces the target's maximum hit points by a further 2d8.

## Description

Possibly drain a target's hit points by 2d8. The target dies if its hit points are reduced to 0.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~16 + modifiers**: 2d8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_LifeDrain_Wraith`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Life Drain

**[Life Drain](../../conditions/life-drain-condition.md)**

Duration: Until [long rest](../../core-rules/resting.md)

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Hit point maximum reduced by 2d8. Creature will die if its hit point maximum is reduced to 0.

## How to learn

Used by creatures: [Mummy (wraith)](../../creatures/mummy-wraith.md), [Daddy](../../creatures/daddy.md), and [Wraith](../../races/wraith.md)
