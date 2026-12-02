---
id: charge-deep-rothe
title_en: Charge (Deep Rothé)
section: features/actions
source_url: https://bg3.wiki/wiki/Charge_(Deep_Rothé)
source_revision: 416998
source_lastmod: '2026-11-28T13:21:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Movement-expending actions
- Sources of Piercing damage
- Bugs
- Rush actions
uids:
- Rush_Rush_DeepRothe
properties:
  Cost: Action + Movement Speed
  'Damage: 1~6 + modifiers': 1d6 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'AoE: 9 m (30 ft) Line'
---

# Charge (Deep Rothé)

> This article is about the version of the ability available in wild shape form. For the version used by Deep Rothé creatures, see [Frenzied Charge](https://bg3.wiki/wiki/Frenzied_Charge). For other uses, see [Charge (disambiguation)](https://bg3.wiki/wiki/Charge_(disambiguation)).

**Charge** is a [Wild Shape: Deep Rothé](wild-shape-deep-rothe.md) action. Deep Rothé use this ability to ram into enemies in a straight line, dealing piercing damage and possibly knocking them prone.

## Description

Charge forward, attacking all enemies in the way and possibly knocking them [Prone](../../conditions/prone.md).

Doesn't provoke Opportunity Attacks.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Movement Speed](../../core-rules/resources.md)
- **Damage: 1~6 + modifiers**: 1d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - AoE: 9 m (30 ft) Line

## At higher levels

- At Level 4, this attack deals an additional 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage.
- At Level 8, this additional damage becomes 1d8 [Piercing](../../core-rules/damage-types/piercing.md).
- At Level 12, this additional damage becomes 1d10 [Piercing](../../core-rules/damage-types/piercing.md).

## Technical details

UID

`Rush_Rush_DeepRothe`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag))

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

Used by creatures: [Wild Shape: Deep Rothé](wild-shape-deep-rothe.md)

## Bugs

- This ability can target dead creatures, leading to unintended interactions with other on-hit effects such as [Cull the Weak](../illithid-powers/cull-the-weak.md).
