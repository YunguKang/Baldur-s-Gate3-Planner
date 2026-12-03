---
id: multiattack-mummy
title_en: Multiattack (Mummy)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Mummy)
source_revision: 421162
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Necrotic damage
- Bugs
uids:
- Target_Multiattack_Mummy
properties:
  Cost: Action
  'Damage: 10~60 + modifiers': 2d6 + Strength modifier Bludgeoning + 3d6 Necrotic + 2d6 + Strength modifier Bludgeoning + 3d6 Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: Frightened creature'
  - 'Recharge: Per turn'
---

# Multiattack (Mummy)

> This article is about the Multiattack action used by Mummies. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to [Mummies](https://bg3.wiki/wiki/Mummy_(Race)) that allows them to deal damage twice to a target that is [Frightened](https://bg3.wiki/wiki/Frightened).

## Description

Aim multiple attacks at a target that is [Frightened](https://bg3.wiki/wiki/Frightened). Each one deals 2d6 [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning) and 3d6 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 10~60 + modifiers**: 2d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 3d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)+ 2d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 3d6 [Necrotic](https://bg3.wiki/wiki/Necrotic)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Targets: [Frightened](https://bg3.wiki/wiki/Frightened) creature
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Mummy`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Mummy Rot

**[Mummy Rot](https://bg3.wiki/wiki/Mummy_Rot)**

Duration: 10 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Your maximum hit points are reduced by 8. You cannot be healed.

## How to learn

Used by creatures: [Mummy](https://bg3.wiki/wiki/Mummy)

## Notes

- Each hit has an independent saving throw to apply [Mummy Rot](https://bg3.wiki/wiki/Mummy_Rot).
- The target of this attack must be affected by the [Frightened](https://bg3.wiki/wiki/Frightened) condition proper, not a similar effect in the [Frightened status group](https://bg3.wiki/wiki/Frightened_(status_group)).

## Bugs

- The tooltip for this attack incorrectly lists a Wisdom saving throw.
