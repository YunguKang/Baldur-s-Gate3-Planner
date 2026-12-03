---
id: destructive-wave-necrotic
title_en: 'Destructive Wave: Necrotic'
section: spells/level-5
source_url: https://bg3.wiki/wiki/Destructive_Wave:_Necrotic
source_revision: 280057
source_lastmod: '2026-11-28T13:27:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Thunder damage
- Sources of Necrotic damage
uids:
- Shout_DestructiveWave_Necrotic
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 10~60': 5d6 Thunder + 5d6 Necrotic
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 9 m (30 ft)'
---

# Destructive Wave: Necrotic

**Destructive Wave: Necrotic** is a [level 5 evocation spell](../spells.md). This spell allows the caster to create a massive shockwave that damages enemies and can possibly knock them prone.

## Description

Emit a shockwave of malevolent thunder that damages nearby enemies and possibly knocks them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 5 Spell Slot](../spells.md)
- **Damage: 10~60**: 5d6 [Thunder](../../core-rules/damage-types/thunder.md)+ 5d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: 9 m (30 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Shout_DestructiveWave_Necrotic`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

This spell is a variation of:<br>[Destructive Wave](destructive-wave.md)
