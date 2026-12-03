---
id: multiattack-owlbear
title_en: Multiattack (Owlbear)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Owlbear)
source_revision: 421163
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Sources of Piercing damage
- Actions that push or pull
uids:
- Target_Multiattack_Owlbear
properties:
  Cost: Action
  'Damage: 3~26 + modifiers': 2d8 + Strength modifier Slashing + 1d10 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Owlbear)

> This article is about the Multiattack action used by Owlbears. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action that allows an [Owlbear](../../creatures/owlbear.md) to hit an enemy twice after entering a [Rage](../../conditions/owlbears-rage.md). This attack is exclusive to Owlbear creatures and not available to [druids](../../classes/druid.md) in [Wild Shape: Owlbear](wild-shape-owlbear.md) form.

## Description

Aim multiple attacks at a target. If the second attack hits, the target is pushed back 1.5 m (5 ft) and knocked [Prone](../../conditions/prone.md).

Owlbear must be under the effects of [Owlbear's Rage](../../conditions/owlbears-rage.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~26 + modifiers**: 2d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 1d10 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - Pushes: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Owlbear`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Owlbear](../../creatures/owlbear.md)
