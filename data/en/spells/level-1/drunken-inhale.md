---
id: drunken-inhale
title_en: Drunken Inhale
section: spells/level-1
source_url: https://bg3.wiki/wiki/Drunken_Inhale
source_revision: 448339
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Poison damage
- Bugs
- Actions that push or pull
uids:
- Zone_Inhale_Djinni
properties:
  Cost: Action
  'Damage: 4~32': 4d8 Poison
  Details:
  - 'CON Save (Spell save DC) (On Save: Target still takes one quarter damage, but are not pulled closer or made Drunk.)'
  - 'Range: Self'
  - 'AoE: 5 m (17 ft) Cone'
  - 'Pulls: 8 m (27 ft)'
---

# Drunken Inhale

**Drunken Inhale** is a [level 1 evocation spell](../spells.md). This spell allows spellcasters to damage and intoxicate creatures in an area in front of them. It cannot be learned by party members.

## Description

Compel foes toward you with an intoxicating wind that makes them [Drunk](../../conditions/drunk.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~32**: 4d8 [Poison](../../core-rules/damage-types/poison.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Target still takes one quarter damage, but are not pulled closer or made Drunk.)
  - Range: Self
  - AoE: 5 m (17 ft) Cone
  - Pulls: 8 m (27 ft)

## At higher levels

Casting this spell at a higher level grants no additional benefit.

## Technical details

UID

`Zone_Inhale_Djinni`

Spell flags

[AddFallDamageOnLand](../technical/addfalldamageonland-spell-flag.md), [HasSomaticComponent](../technical/hassomaticcomponent-spell-flag.md), [HasVerbalComponent](../technical/hasverbalcomponent-spell-flag.md), [IsHarmful](../technical/isharmful-spell-flag.md), [IsSpell](../technical/isspell-spell-flag.md)

## Condition: Drunk

**[Drunk](../../conditions/drunk.md)**

Duration: 1 turn

- Has [Disadvantage](../../core-rules/advantage.md) on [Dexterity](../../core-rules/abilities/dexterity.md) and [Charisma](../../core-rules/abilities/charisma.md) [Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures: [Planar Ally: Djinni](../level-6/planar-ally-djinni.md)

## Bugs

- Due to a coding error, targets are not pulled closer to the Djinni on a failed saving throw.
- The tooltip says that targets still take half damage on a successful save, but they actually take (2d8)/2 [Poison](../../core-rules/damage-types/poison.md) damage which is a quarter of the normal damage.
