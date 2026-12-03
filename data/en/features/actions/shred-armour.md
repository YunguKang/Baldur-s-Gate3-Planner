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

**Shred Armour** is a special attack available in [Wild Shape: Sabre-Toothed Tiger](https://bg3.wiki/wiki/Wild_Shape:_Sabre-Toothed_Tiger) form. It deals slightly less damage than the basic [Bite](https://bg3.wiki/wiki/Bite_(Sabre-Toothed_Tiger)) attack, but it reduces the target's [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2.

## Description

Rip into a target's weaknesses, reducing their [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~8 + modifiers**: 2d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## At higher levels

This attack deals scaling bonus damage at higher levels:

- +1d6 [Slashing](https://bg3.wiki/wiki/Slashing) at level 4
- +1d8 [Slashing](https://bg3.wiki/wiki/Slashing) at level 8
- +1d10 [Slashing](https://bg3.wiki/wiki/Slashing) at level 12

## Technical details

UID

`Target_RipandShred_SaberTooth_Tiger`

Spell flags

[IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Shredded Armour

**[Shredded Armour](https://bg3.wiki/wiki/Shredded_Armour)**

Duration: 2 turns

- [Armour Class](https://bg3.wiki/wiki/Armour_Class) has been reduced by 2.
- Removed by healing.

## How to learn

Used by creatures: [Wild Shape: Sabre-Toothed Tiger](https://bg3.wiki/wiki/Wild_Shape:_Sabre-Toothed_Tiger)

## Notes

- Multiple applications of [Shredded Armour](https://bg3.wiki/wiki/Shredded_Armour) do not stack.

## Bugs

- The in-game description for this action states that armour class is reduced by 1. However, the reduction is applied by the condition [Shredded Armour](https://bg3.wiki/wiki/Shredded_Armour), which reduces it by 2.
