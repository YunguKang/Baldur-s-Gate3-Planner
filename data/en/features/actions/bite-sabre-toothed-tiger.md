---
id: bite-sabre-toothed-tiger
title_en: Bite (Sabre-Toothed Tiger)
section: features/actions
source_url: https://bg3.wiki/wiki/Bite_(Sabre-Toothed_Tiger)
source_revision: 416484
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
uids:
- Target_Bite_SaberTooth
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Bite (Sabre-Toothed Tiger)

> This article is about the variant of Bite available in Sabre-Toothed Tiger wild shape form. For other uses, see [Bite (disambiguation)](https://bg3.wiki/wiki/Bite_(disambiguation)).

**Bite** is the basic attack available in [Wild Shape: Sabre-Toothed Tiger](wild-shape-sabre-toothed-tiger.md) form. It has a chance to knock targets [Prone](../../conditions/prone.md) which makes them susceptible to [Jugular Strike](jugular-strike.md).

## Description

Bite a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

- At level 4, this attack deals an additional 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage.
- At level 8, this additional damage becomes 1d8 [Piercing](../../core-rules/damage-types/piercing.md).
- At level 12, this additional damage becomes 1d10 [Piercing](../../core-rules/damage-types/piercing.md).

## Technical details

UID

`Target_Bite_SaberTooth`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Wild Shape: Sabre-Toothed Tiger](wild-shape-sabre-toothed-tiger.md)

## Notes

- Unlike most Wild Shape actions, this attack has a fixed DC of 14 which does not scale with the druid's spellcasting modifier.
