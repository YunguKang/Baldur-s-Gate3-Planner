---
id: umbral-tangle
title_en: Umbral Tangle
section: features/actions
source_url: https://bg3.wiki/wiki/Umbral_Tangle
source_revision: 414548
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Strength saving throws
- Actions
- Sources of Necrotic damage
- Patch 8 content
uids:
- Shout_UmbraEntangle
properties:
  Cost: Action
  'Damage: 2~12': 2d6 Necrotic
  Details:
  - 'STR Save (Spell save DC) (On Save: Halve the damage taken)'
  - 'Range: Self'
  - 'AoE: 3 m (10 ft) Radius'
---

# Umbral Tangle

**Umbral Tangle** is a class action exclusive to [Nimbus](../../creatures/nimbus.md) and [Splintered Shadow Hound](../../creatures/splintered-shadow-hound.md) that lets them trap nearby enemies.

## Description

Trap your enemies in shadowy vines.

On a successful save, the target still takes half damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12**: 2d6 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) (On Save: Halve the damage taken)
  - Range: Self
  - AoE: 3 m (10 ft) Radius

## Technical details

UID

`Shout_UmbraEntangle`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Condition: Shadow-Cursed Vines

**[Shadow-Cursed Vines](../../conditions/shadow-cursed-vines-condition.md)**

Duration: 3 turns

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't move and takes 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md)[DRS](../../core-rules/damage-mechanics.md) damage per turn. [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).

## How to learn

Used by creatures: [Nimbus](../../creatures/nimbus.md)

## Notes

- This attack uses the hound's spell save DC, not the sorcerer's. It is based on the hound's Wisdom, so the only way to increase the DC is to consume a [Elixir of Battlemage's Power](../../items/consumables/elixir-of-battlemages-power.md) with the hound.
