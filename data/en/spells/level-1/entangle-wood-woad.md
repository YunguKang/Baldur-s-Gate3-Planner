---
id: entangle-wood-woad
title_en: Entangle (Wood Woad)
section: spells/level-1
source_url: https://bg3.wiki/wiki/Entangle_(Wood_Woad)
source_revision: 418247
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Strength saving throws
- Actions
uids:
- Target_Entangle_WoodWoad
properties:
  Cost: Action
  Details:
  - STR Save (DC 12)
  - 'Range: 6 m (20 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - 'Creates Area: Twisting Vines'
  - Concentration
---

# Entangle (Wood Woad)

> For the normal leveled spell, see [Entangle](entangle.md).

**Entangle** is a [level 1 conjuration spell](../spells.md). It is a variant of [Entangle](entangle.md) available to [wood woads](../../creatures/wood-woad.md). Compared to the standard spell, it has a significantly shorter range, but larger area of effect. It cannot be learned by party members.

## Description

Create a vine surface, slowing down creatures, possibly [Entangling](../../conditions/entangled.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 12)
  - Range: 6 m (20 ft)
  - AoE: 6 m (20 ft) Radius
  - Creates Area: Twisting Vines
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_Entangle_WoodWoad`

Spell flags

[HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Area: Twisting Vines

**[Twisting Vines](../../core-rules/surfaces/twisting-vines.md)**Duration: 10 turnsAoE: 6 m (20 ft) Radius Difficult terrain - movement speed is halved and creatures may become Entangled. Entangled creatures cannot move. Type: [Surface](../../core-rules/areas.md) Condition: Entangled **[Entangled](../../conditions/entangled.md)**Duration: 1 turn[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Cannot move.<br>• [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Wood Woad](../../creatures/wood-woad.md)

## Notes

- Wood woads have two near identical versions of this ability (`Target_Entangle_WoodWoad` and `Target_Entangle_WoodWoad_Hardcore`) which differ only in the radius of the area of effect. When you conjure a wood woad through [Fallen Lover](../../features/actions/fallen-lover.md), you will see both versions on the hotbar.
