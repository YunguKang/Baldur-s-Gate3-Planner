---
id: recast-sunbeam
title_en: Recast Sunbeam
section: spells/level-6
source_url: https://bg3.wiki/wiki/Recast_Sunbeam
source_revision: 446298
source_lastmod: '2026-11-28T13:26:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Radiant damage
uids:
- Zone_Sunbeam_Recreate
properties:
  Cost: Action
  'Damage: 6~48': 6d8 Radiant
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 18 m (60 ft) Line'
---

# Recast Sunbeam

**Recast Sunbeam** is a [level 6 evocation spell](../spells.md). This spell allows spellcasters to project a beam of light, Blinding and dealing Radiant damage to everything in its path. It can then be recast on subsequent turns without expending a Spell Slot.

## Description

Call forth another beam of light that sears and [Blinds](../../conditions/blinded.md) all creatures in its path, without expending a [spell slot](../spells.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~48**: 6d8 [Radiant](../../core-rules/damage-types/radiant.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 18 m (60 ft) Line

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_Sunbeam_Recreate`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## Condition: Blinded (Sunbeam)

**[Blinded](https://bg3.wiki/wiki/Blinded_(Sunbeam))**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by spells:

- [Sunbeam](sunbeam.md)
