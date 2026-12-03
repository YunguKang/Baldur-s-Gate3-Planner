---
id: ominous-bite
title_en: Ominous Bite
section: features/actions
source_url: https://bg3.wiki/wiki/Ominous_Bite
source_revision: 421495
source_lastmod: '2026-11-26T17:35:11Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee weapon attacks
- Actions
- Sources of Piercing damage
- Bugs
- Patch 8 content
- Resource replenishing actions
properties:
  Cost: Action
  'Damage: 3~18': 3d6 Piercing
  Details:
  - Melee Weapon Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Ominous Bite

**Ominous Bite** is a [Hound of Ill Omen](../../creatures/nimbus.md) class action that allows them to place an omen on enemy targets.

## Description

Bite a target and possibly place an [Omen](../../conditions/hounds-omen.md) on them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18**: 3d6 [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Condition: Omen of Acid

**[Omen of Acid](../../conditions/omen-of-acid.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- If the affected entity is dealt 1 [Acid](../../core-rules/damage-types/acid.md) damage, the owner of the hound will regain 1 [Sorcery Point](../../core-rules/sorcery-point.md).

## Condition: Omen of Cold

**[Omen of Cold](../../conditions/omen-of-cold.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- If the affected entity is dealt 1 [Cold](../../core-rules/damage-types/cold.md) damage, the owner of the hound will regain 1 [Sorcery Point](../../core-rules/sorcery-point.md).

## Condition: Omen of Fire

**[Omen of Fire](../../conditions/omen-of-fire.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- If the affected entity is dealt 1 [Fire](../../core-rules/damage-types/fire.md) damage, the owner of the hound will regain 1 [Sorcery Point](../../core-rules/sorcery-point.md).

## Condition: Omen of Lightning

**[Omen of Lightning](../../conditions/omen-of-lightning.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- If the affected entity is dealt 1 [Lightning](../../core-rules/damage-types/lightning.md) damage, the owner of the hound will regain 1 [Sorcery Point](../../core-rules/sorcery-point.md).

## Condition: Omen of Thunder

**[Omen of Thunder](../../conditions/omen-of-thunder.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- If the affected entity is dealt 1 [Thunder](../../core-rules/damage-types/thunder.md) damage, the owner of the hound will regain 1 [Sorcery Point](../../core-rules/sorcery-point.md).

## Condition: Omen of Poison

**[Omen of Poison](../../conditions/omen-of-poison.md)**

Duration: 3 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- If the affected entity is dealt 1 [Poison](../../core-rules/damage-types/poison.md) damage, the owner of the hound will regain 1 [Sorcery Point](../../core-rules/sorcery-point.md).

## How to learn

Classes:

- Class level 6: [Shadow Magic](../../classes/subclasses/shadow-magic.md)

Used by creatures: [Hound of Ill Omen](hound-of-ill-omen.md)

## Notes

- The save for this attack uses the hound's spell save DC, not the sorcerer's. It is based on the hound's Wisdom, so the only way to increase the DC is to consume a [Elixir of Battlemage's Power](../../items/consumables/elixir-of-battlemages-power.md) with the hound.
- If the target fails its save, the omen applied to it is randomly determined by a series of dice rolls.*[See: Bugs]*
  - [Omen of Acid](../../conditions/omen-of-acid.md) has a 50% chance of being applied.
  - [Omen of Cold](../../conditions/omen-of-cold.md) has a 25% chance of being applied.
  - [Omen of Fire](../../conditions/omen-of-fire.md) has a 12.5% chance of being applied.
  - [Omen of Lightning](../../conditions/omen-of-lightning.md) has a 6.25% chance of being applied.
  - [Omen of Thunder](../../conditions/omen-of-thunder.md) has a 3.125% chance of being applied.
  - [Omen of Poison](../../conditions/omen-of-poison.md) has a 3.125% chance of being applied.
- More than one omen can be active on the same target at once, provided that they are different elements. Omens of the same element cannot be applied as one already active; the roll for the element will be skipped and the next element will be rolled for instead.
- The damage to trigger the omen can come from any source.

## Bugs

- The method by which each omen condition is rolled for is bugged in comparison to Larian's intended method due to a miscoded `khn function`. See the [Hound's Omen](../../conditions/hounds-omen.md) page for additional information.
- After dealing the correct damage type to an enemy afflicted with an omen, the sorcerer receives a condition named "Hound's Omen: Sorcery Point" for one turn which lacks an icon.
- Despite being a melee weapon attack, Ominous Bite is not affected by any damage modifiers that would normally apply to weapon attacks, such as [Inquisitor's Might](../../conditions/inquisitors-might-condition.md) or [Elixir of the Colossus](../../items/consumables/elixir-of-the-colossus.md).
