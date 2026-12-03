---
id: overwhelming-grief
title_en: Overwhelming Grief
section: spells/level-4
source_url: https://bg3.wiki/wiki/Overwhelming_Grief
source_revision: 444589
source_lastmod: '2026-11-28T13:27:45Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Necromancy spells
- Constitution saving throws
- Bonus actions
- Sources of Necrotic damage
uids:
- Target_SHA_Justiciar_OverwhelmingGrief
properties:
  Cost: Bonus Action
  'Damage: 2~12': 1d8 Necrotic + 1d4 Necrotic (Per turn)
  Details:
  - 'CON Save (DC 14) (On Save: Targets still take 1d6 Necrotic damage.)'
  - 'Range: 6 m (20 ft)'
  - 'AoE: 3 m (10 ft) Radius'
  - 'Targets: All enemies in the radius'
---

# Overwhelming Grief

> See also: [Beckoning Darkness](beckoning-darkness.md)

**Overwhelming Grief** is a [level 4 necromancy spell](../spells.md). This spell deals minor necrotic damage upfront and inflicts a curse that causes additional recurring necrotic damage under certain conditions. It cannot be learned by party members.

## Description

The Justiciar strikes at their foe's brain with pure malice, inflicting [Call of the Dark Lady](../../conditions/call-of-the-dark-lady.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 2~12**: 1d8 [Necrotic](../../core-rules/damage-types/necrotic.md)+ 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) (Per turn)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14) (On Save: Targets still take 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage.)
  - Range: 6 m (20 ft)
  - AoE: 3 m (10 ft) Radius
  - Targets: All enemies in the radius

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_SHA_Justiciar_OverwhelmingGrief`

Spell flags

[HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsEnemySpell](../technical/isenemyspell-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Call of the Dark Lady

**[Call of the Dark Lady](../../conditions/call-of-the-dark-lady.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)

- When it starts its turn in a Lightly or Heavily [Obscured](../../core-rules/obscurity.md) area, the affected entity takes 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md). Attacks made by the [Justiciar](../../creatures/justiciar-crusader.md) in its [Umbral Form](../../conditions/umbral-form.md) deal an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage to the entity.

## How to learn

Used by creatures: [Justiciar Crusader](../../creatures/justiciar-crusader.md), [Justiciar Crusader Nightmist](https://bg3.wiki/wiki/Justiciar_Crusader_Nightmist), and [Justiciar Crusader Owltalon](https://bg3.wiki/wiki/Justiciar_Crusader_Owltalon)
