---
id: urticating-hairs
title_en: Urticating Hairs
section: features/actions
source_url: https://bg3.wiki/wiki/Urticating_Hairs
source_revision: 426969
source_lastmod: '2026-11-28T13:27:49Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Piercing damage
uids:
- Projectile_UrticatingHair_Spider
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': 2d6 + Dexterity modifier Piercing
  Details:
  - Attack Roll
  - CON Save (DC 14)
  - 'Range: 18 m (60 ft)'
---

# Urticating Hairs

**Urticating Hairs** is a class action used by some spiders.

## Description

Eject barbed bristles at a target and possibly [Blind](../../conditions/blindness-condition.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 14)
  - Range: 18 m (60 ft)

## Technical details

UID

`Projectile_UrticatingHair_Spider`

## Condition: Blindness

**[Blindness](../../conditions/blindness-condition.md)**

Duration: 6 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).
- At the end of each turn, the affected creature rolls a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) against the [Spell Save DC](../../core-rules/dice-rolls.md) of the caster. If successful, the condition is removed.

## How to learn

Used by creatures: [Conjured Spider (Shooting Spider Companion)](../../creatures/conjured-spider-shooting-spider-companion.md), [Smaller Giant Spider](../../creatures/smaller-giant-spider.md), and [Larger Giant Spider](../../creatures/larger-giant-spider.md)

## Notes

- This action uses the creature's [Strength](../../core-rules/abilities/strength.md) modifier for the [attack roll](../../core-rules/attacks.md), but its [Dexterity](../../core-rules/abilities/dexterity.md) modifier for the damage roll.
