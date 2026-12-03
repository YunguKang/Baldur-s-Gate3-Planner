---
id: hex-dexterity
title_en: Hex (Dexterity)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hex_(Dexterity)
source_revision: 279076
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Enchantment spells
- Bonus actions
- Sources of Necrotic damage
uids:
- Target_Hex_Dexterity
properties:
  Cost: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': 1d6 Necrotic (Per attack)
  Details:
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Hex (Dexterity)

**Hex (Dexterity)** is a [level 1 enchantment spell](../spells.md). This spell allows spellcasters to put a curse on a creature and deal additional Necrotic damage to them. The curse also imposes Disadvantage on the creature's Dexterity checks.

## Description

Deal an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage when you attack the target and impart [Disadvantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Checks](../../core-rules/abilities.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Level 1 Spell Slot](../spells.md)
- **Damage: 1~6**: 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) (Per attack)
- **Details**
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Hex_Dexterity`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Grants:

- [Reapply Hex](../../features/actions/reapply-hex.md)

## Condition: Hexed: Dexterity

**[Hexed: Dexterity](../../conditions/hexed-dexterity.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Creature suffers an additional 1d6 [Necrotic](../../core-rules/damage-types/necrotic.md) damage from the spellcaster.
- It also has [Disadvantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) [Checks](../../core-rules/abilities.md).

## How to learn

This spell is a variation of:<br>[Hex](hex.md)
