---
id: infectious-bite-wolf-companion
title_en: Infectious Bite (Wolf Companion)
section: features/actions
source_url: https://bg3.wiki/wiki/Infectious_Bite_(Wolf_Companion)
source_revision: 419738
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Necrotic damage
- Bugs
uids:
- Target_InfectiousBite_Wolf
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Dexterity modifier Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Infectious Bite (Wolf Companion)

> This article is about the version of the attack used by Beast Master wolves. For the version used by rats, see [Infectious Bite (Rat)](https://bg3.wiki/wiki/Infectious_Bite_(Rat)).

**Infectious Bite** is a [Wolf Companion](https://bg3.wiki/wiki/Wolf_Companion) action that replaces the standard [Bite](https://bg3.wiki/wiki/Bite_(Wolf)) action after level 5.

## Description

Bite a target and possibly turn it [Septic](https://bg3.wiki/wiki/Septic).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~8 + modifiers**: 2d4 + [Dexterity modifier](https://bg3.wiki/wiki/Dexterity#Dexterity_modifier_chart) [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_InfectiousBite_Wolf`

Spell flags

[IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Septic

**[Septic](https://bg3.wiki/wiki/Septic)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity has its [Constitution](https://bg3.wiki/wiki/Constitution) reduced by 1, and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on Constitution [Saving Throws](https://bg3.wiki/wiki/Saving_Throw)

## How to learn

Classes:

- Class level 5: [Beast Master](https://bg3.wiki/wiki/Beast_Master)

Used by creatures: [Lupus Major](https://bg3.wiki/wiki/Lupus_Major) and [Lupus Optumus](https://bg3.wiki/wiki/Lupus_Optumus)

## Bugs

- The description states that Septic is applied for 3 turns; it is only applied for 2.
