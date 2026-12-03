---
id: winters-breath
title_en: Winter's Breath
section: features/actions
source_url: https://bg3.wiki/wiki/Winter's_Breath
source_revision: 439012
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Cold damage
uids:
- Zone_WintersBreath_Elemental_Water
properties:
  Cost: Action
  'Damage: 4~24': 4d6 Cold
  Details:
  - 'CON Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'Range: Self'
  - 'AoE: 6 m (20 ft) Cone'
  - 'Creates Area: Ice'
---

# Winter's Breath

**Winter's Breath** is an Action unique to the [Water Elemental](../../creatures/water-elemental.md).

## Description

Exhale a freezing torrent of ice. [Burning](../../conditions/burning.md) creatures undergo rapid cooling and become [Brittle](../../conditions/brittle.md). Has no effect on inanimate objects.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24**: 4d6 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Targets still take half damage.)
  - Range: Self
  - AoE: 6 m (20 ft) Cone
  - Creates Area: Ice

## Technical details

UID

`Zone_WintersBreath_Elemental_Water`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Brittle

**[Brittle](../../conditions/brittle.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity has been rapidly cooled while aflame, making it [Vulnerable](../../core-rules/resistances.md) to [Thunder](../../core-rules/damage-types/thunder.md) and [Bludgeoning](../../core-rules/damage-types/bludgeoning.md) damage.
- Takes 2d6 [Cold](../../core-rules/damage-types/cold.md) damage at the start of their turn.

## Area: Ice

**[Ice](../../core-rules/surfaces/ice.md)**Duration: 2 turns Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Used by creatures: [Water Elemental](../../creatures/water-elemental.md)

## Notes

- When the ice created by this attack melts, it leaves behind a water surface that lasts indefinitely.
- This action normally has a spell save DC of 16, as the Water Elemental uses [Strength](../../core-rules/abilities/strength.md) as its spellcasting ability. This means the DC can be reliably increased by giving it Strength-setting elixirs, such as the [Elixir of Hill Giant Strength](../../items/consumables/elixir-of-hill-giant-strength.md) (Strength 21 raises the DC to 17) or the [Elixir of Cloud Giant Strength](../../items/consumables/elixir-of-cloud-giant-strength.md) (Strength 27 raises the DC to 20).
