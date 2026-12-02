---
id: paralyzing-ray
title_en: Paralyzing Ray
section: spells/level-3
source_url: https://bg3.wiki/wiki/Paralyzing_Ray
source_revision: 421682
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Necromancy spells
- Constitution saving throws
- Actions
uids:
- Target_MAG_Spectator_ParalyzingRay
properties:
  Cost: Action
  Details:
  - CON Save (Spell save DC)
  - 'Range: 18 m (60 ft)'
---

# Paralyzing Ray

> This article is about the version available through the Burnished Ring. For the version used by spectator NPCs, see [Paralysing Ray](https://bg3.wiki/wiki/Paralysing_Ray).

**Paralyzing Ray** is a [level 3 necromancy spell](../spells.md). It [paralyses](../../conditions/paralysed.md) its target.

## Description

[Paralyses](../../conditions/paralysed.md) its target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 18 m (60 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_MAG_Spectator_ParalyzingRay`

Spell flags

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by items:

- [Burnished Ring](../../equipment/rings/burnished-ring.md) (Recharge: [Long rest](../../core-rules/resting.md))
