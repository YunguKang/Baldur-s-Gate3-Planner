---
id: shred-armour
title_en: Shred Armour
section: features/actions
source_url: https://bg3.wiki/wiki/Shred_Armour
source_revision: 423179
source_lastmod: '2026-11-28T13:26:03Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
- Bugs
uids:
- Target_RipandShred_SaberTooth_Tiger
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Shred Armour

**Shred Armour** is a special attack available in [Wild Shape: Sabre-Toothed Tiger](wild-shape-sabre-toothed-tiger.md) form. It deals slightly less damage than the basic [Bite](bite-sabre-toothed-tiger.md) attack, but it reduces the target's [Armour Class](../../core-rules/armour-class.md) by 2.

## Description

Rip into a target's weaknesses, reducing their [Armour Class](../../core-rules/armour-class.md) by 2.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## At higher levels

This attack deals scaling bonus damage at higher levels:

- +1d6 [Slashing](../../core-rules/damage-types/slashing.md) at level 4
- +1d8 [Slashing](../../core-rules/damage-types/slashing.md) at level 8
- +1d10 [Slashing](../../core-rules/damage-types/slashing.md) at level 12

## Technical details

UID

`Target_RipandShred_SaberTooth_Tiger`

Spell flags

[IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Shredded Armour

**[Shredded Armour](../../conditions/shredded-armour.md)**

Duration: 2 turns

- [Armour Class](../../core-rules/armour-class.md) has been reduced by 2.
- Removed by healing.

## How to learn

Used by creatures: [Wild Shape: Sabre-Toothed Tiger](wild-shape-sabre-toothed-tiger.md)

## Notes

- Multiple applications of [Shredded Armour](../../conditions/shredded-armour.md) do not stack.

## Bugs

- The in-game description for this action states that armour class is reduced by 1. However, the reduction is applied by the condition [Shredded Armour](../../conditions/shredded-armour.md), which reduces it by 2.
