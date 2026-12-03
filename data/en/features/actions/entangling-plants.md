---
id: entangling-plants
title_en: Entangling Plants
section: features/actions
source_url: https://bg3.wiki/wiki/Entangling_Plants
source_revision: 378391
source_lastmod: '2026-11-28T13:28:23Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Actions
uids:
- Shout_EntanglingPlants_Blight_Vine
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'Creates Area: Shadow-Cursed Vines'
  - 'Recharge: Per turn'
---

# Entangling Plants

**Entangling Plants** is a [class action](../../core-rules/actions.md) exclusive to [Shadow-Cursed Vine Blights](../../creatures/shadow-cursed-vine-blight.md) which creates an area of [Shadow-Cursed Vines](../../core-rules/surfaces/shadow-cursed-vines.md) around the blight.

## Description

Sprout cursed roots and vines all around you, slowing non-plant creatures and possibly [Entangling](../../conditions/shadow-cursed-vines-condition.md) enemies.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Creates Area: Shadow-Cursed Vines
  - Recharge: Per turn

## Technical details

UID

`Shout_EntanglingPlants_Blight_Vine`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## Area: Shadow-Cursed Vines

**[Shadow-Cursed Vines](../../core-rules/surfaces/shadow-cursed-vines.md)**Duration: 2 turnsAoE: 5 m (17 ft) Radius The vines deal 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md) damage per turn, are [Difficult Terrain](../../conditions/difficult-terrain-vines.md), and can [Entangle](../../conditions/shadow-cursed-vines-condition.md) creatures. Type: [Surface](../../core-rules/areas.md) Condition: Shadow-Cursed Vines **[Shadow-Cursed Vines](../../conditions/shadow-cursed-vines-condition.md)**Duration: 1 turn[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Affected entity can't move and takes 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md)[DRS](../../core-rules/damage-mechanics.md) damage per turn. [Attack Rolls](../../core-rules/attacks.md) against it have [Advantage](../../core-rules/advantage.md), while its Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md). Condition: Difficult Terrain: Vines **[Difficult Terrain: Vines](../../conditions/difficult-terrain-vines.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Used by creatures: [Shadow-Cursed Vine Blight](../../creatures/shadow-cursed-vine-blight.md)
