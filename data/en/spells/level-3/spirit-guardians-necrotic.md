---
id: spirit-guardians-necrotic
title_en: Spirit Guardians (Necrotic)
section: spells/level-3
source_url: https://bg3.wiki/wiki/Spirit_Guardians_(Necrotic)
source_revision: 423469
source_lastmod: '2026-11-28T13:23:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Wisdom saving throws
- Actions
- Sources of Necrotic damage
uids:
- Shout_SpiritGuardians_Necrotic
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 3~24': 3d8 Necrotic
  Details:
  - 'WIS Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
  - Concentration
---

# Spirit Guardians (Necrotic)

> This article is about the necrotic variation of the spell. For other uses, see [Spirit Guardians (disambiguation)](../../disambiguation/spirit-guardians-disambiguation.md).

**Spirit Guardians: Necrotic** is a [level 3 conjuration spell](../spells.md). This spell is a variation of the spell [Spirit Guardians](spirit-guardians.md). This variant deals [Necrotic](../../core-rules/damage-types/necrotic.md) damage as well as slows the [Movement](../../core-rules/resources.md) of nearby enemies.

## Description

Call forth spirits to protect the area around you.

Nearby enemies take 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage per turn, and their [Movement Speed](../../core-rules/resources.md) is halved. Lasts for 10 turns.

Caster can't become [Invisible](../../conditions/invisible.md) while [Concentrating](../../core-rules/concentration.md) on this spell.

## Properties

- **Cost**: [Action](../../core-rules/resources.md) + [Level 3 Spell Slot](../spells.md)
- **Damage: 3~24**: 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 3 m (10 ft) Radius
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

When the spell is cast using a 4th Level spell slot or higher, damage increases by 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md) damage for each spell slot level above 3rd.

## Technical details

UID

`Shout_SpiritGuardians_Necrotic`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Spirit Guardians Aura

**[Spirit Guardians Aura](../../conditions/spirit-guardians-aura.md)**

Duration: 10 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Spirits protect the affected entity, damaging enemies within 3 m (10 ft) and halving their [movement speed](../../core-rules/resources.md).
- Damage dealt is 3d8 [Radiant](../../core-rules/damage-types/radiant.md) or 3d8 [Necrotic](../../core-rules/damage-types/necrotic.md) plus 1d8 per [upcast](../../core-rules/upcasting.md) level.
- Targets succeeding a [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md) take half damage.
- The caster can't become [Invisible](../../conditions/technical/invisible-status-group.md) while concentrating on this spell.

## How to learn

This spell is a variation of:<br>[Spirit Guardians](spirit-guardians.md)
