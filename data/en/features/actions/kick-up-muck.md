---
id: kick-up-muck
title_en: Kick Up Muck
section: features/actions
source_url: https://bg3.wiki/wiki/Kick_Up_Muck
source_revision: 449023
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Zone_Kickup_Boar
properties:
  Cost: Action
  Details:
  - 'Range: Self'
  - 'AoE: 9 m (30 ft) Cone'
  - 'Creates Area: Mud'
---

# Kick Up Muck

**Kick Up Muck** is a class action available to the [Boar Companion](boar-companion.md) summoned by a level 11 [Beast Master](../../classes/subclasses/beast-master.md). It slows creatures within a cone for 2 turns.

## Description

Slather a target in mud, [Slowing](../../conditions/mud-drenched.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - AoE: 9 m (30 ft) Cone
  - Creates Area: Mud

## Technical details

UID

`Zone_Kickup_Boar`

Spell flags

[IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Mud-Drenched

**[Mud-Drenched](../../conditions/mud-drenched.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Thick mud halves your [Movement Speed](../../core-rules/resources.md), and reduces your [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) by 2.

## Area: Mud

**[Mud](../../core-rules/surfaces/mud.md)**Duration: 2 turnsAoE: 9 m (30 ft) Cone Difficult terrain - [movement speed](../../core-rules/resources.md) is halved. Type: [Surface](../../core-rules/areas.md) Condition: Difficult Terrain: Mud **[Difficult Terrain: Mud](../../conditions/difficult-terrain-mud.md)**Duration: Whilst on surface • [Movement speed](../../core-rules/resources.md) halved.

## How to learn

Classes:

- Class level 11: [Beast Master](../../classes/subclasses/beast-master.md)

Used by creatures: [Verres Calamitosus](../../creatures/verres-calamitosus.md)

## Notes

- The [spell save DC](../../core-rules/dice-rolls.md) of the boar companion is [Strength](../../core-rules/abilities/strength.md) so the DC will be 14 by default. This can be increased by feeding the boar an [Elixir of Hill Giant Strength](../../items/consumables/elixir-of-hill-giant-strength.md) or [Elixir of Battlemage's Power](../../items/consumables/elixir-of-battlemages-power.md).

## Bugs

- The in-game tooltip shows the [Slowed](../../conditions/slowed.md) condition, rather than [Mud-Drenched](../../conditions/mud-drenched.md). However, the conditions differ as a Mud-Drenched creature can spend both [Actions](../../core-rules/resources.md) and [Bonus Actions](../../core-rules/resources.md).
