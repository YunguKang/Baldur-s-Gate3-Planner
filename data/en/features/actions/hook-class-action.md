---
id: hook-class-action
title_en: Hook (class action)
section: features/actions
source_url: https://bg3.wiki/wiki/Hook_(class_action)
source_revision: 419575
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
- Actions that push or pull
uids:
- Target_Hook
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': 2d6 + Strength or Dexterity modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 2 m (7 ft)'
---

# Hook (class action)

> This article is about the attack used by Hook Horrors. For the alchemical ingredient, see [Hook](https://bg3.wiki/wiki/Hook).

**Hook** is a the basic attack used by [Hook Horrors](https://bg3.wiki/wiki/Hook_Horror) which can push targets back and possibly inflict [Bleeding](https://bg3.wiki/wiki/Bleeding).

## Description

Lash out at a target to push it back 2 m (7 ft) and possibly make it [Bleed](https://bg3.wiki/wiki/Bleeding).

The target can't be pushed if it is Large or Huge in size.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength or Dexterity modifier](https://bg3.wiki/wiki/Finesse) [Piercing](https://bg3.wiki/wiki/Piercing)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))
  - Melee: 1.5 m (5 ft)
  - Pushes: 2 m (7 ft)

## Technical details

UID

`Target_Hook`

Spell flags

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Used by creatures: [Hook Horror](https://bg3.wiki/wiki/Hook_Horror)
