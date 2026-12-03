---
id: rolans-thunderwave
title_en: Rolan's Thunderwave
section: spells/level-1
source_url: https://bg3.wiki/wiki/Rolan's_Thunderwave
source_revision: 422463
source_lastmod: '2026-11-28T13:28:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Thunder damage
- Actions that push or pull
uids:
- Zone_LOW_Rolan_Thunderwave
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 2~12': 2d6 Thunder
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 1.5 m (5 ft)'
  - 'AoE: 5 m (17 ft) Cube'
  - 'Pushes: 12 m (40 ft)'
---

# Rolan's Thunderwave

> See also: [Thunderwave](thunderwave.md)

**Rolan's Thunderwave** is a [level 1 evocation spell](../spells.md). This spell is a variant of the [Thunderwave](thunderwave.md) spell, unique to [Rolan](../../creatures/rolan.md). It cannot be learned by party members.

## Description

Release a focused blast of thunderous force that pushes targets back 12 m (40 ft) and knocks them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 2 Spell Slot](../spells.md)
- **Damage: 2~12**: 2d6 [Thunder](../../core-rules/damage-types/thunder.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 1.5 m (5 ft)
  - AoE: 5 m (17 ft) Cube
  - Pushes: 12 m (40 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_LOW_Rolan_Thunderwave`

Spell flags

[AddFallDamageOnLand](../technical/addfalldamageonland-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Rolan](../../creatures/rolan.md)

## Notes

- This spell can't be learned by a playable character. It is only available to [Rolan](../../creatures/rolan.md).
- Uniquely, while it costs a spell slot to use, it does not mention any level for the spell slot.
