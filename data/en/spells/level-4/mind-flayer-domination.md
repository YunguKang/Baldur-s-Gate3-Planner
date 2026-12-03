---
id: mind-flayer-domination
title_en: Mind Flayer Domination
section: spells/level-4
source_url: https://bg3.wiki/wiki/Mind_Flayer_Domination
source_revision: 438315
source_lastmod: '2026-11-28T13:25:26Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Enchantment spells
- Intelligence saving throws
- Actions
uids:
- Target_DominatePerson_Mindflayer
properties:
  Cost: Action
  Details:
  - INT Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# Mind Flayer Domination

**Mind Flayer Domination** is a [level 4 enchantment spell](../spells.md). This spell allows [mind flayers](../../races/mind-flayer.md) to [dominate](https://bg3.wiki/wiki/Dominated_(condition)) a nearby [humanoid](../../races/humanoid.md).

## Description

Dominate a nearby humanoid. Allies are unaffected.

Each time the dominated creature takes damage, it may repeat the [Saving Throw](../../core-rules/saving-throws.md) against your domination.

Tadpoled creatures cannot be targeted.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - [INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md)
  - Range: 18 m (60 ft)
  - [Concentration](../../core-rules/concentration.md)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Target_DominatePerson_Mindflayer`

Spell flags

[HasHighGroundRangeExtension](../technical/hashighgroundrangeextension-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [IsConcentration](../technical/isconcentration-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Dominated

**[Dominated](../../conditions/dominated.md)**

Duration: 10 turns

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity will follow and fight alongside the caster of this spell.
- Every time it takes damage, it may break the caster's control over it with a successful Wisdom [Saving Throw](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Mind Flayer](https://bg3.wiki/wiki/Mind_Flayer) and [Illithid Arcanist](../../creatures/illithid-arcanist.md)
