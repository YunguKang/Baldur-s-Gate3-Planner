---
id: sting-cursed-imp
title_en: Sting (Cursed Imp)
section: features/actions
source_url: https://bg3.wiki/wiki/Sting_(Cursed_Imp)
source_revision: 423605
source_lastmod: '2026-11-28T13:28:54Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Melee unarmed attacks
- Bonus actions
- Sources of Piercing damage
- Sources of Poison damage
- Bugs
uids:
- Target_LOW_PlagueShip_Sting_Imp
properties:
  Cost: Bonus Action
  'Damage: 5~28 + modifiers': 1d4 + Dexterity modifier Piercing + 4d6 Poison (On a failed Constitution saving throw)
  Details:
  - Melee Unarmed Attack Roll
  - 'CON Save (DC 11) (On Save: Target takes no additional Poison damage.)'
  - 'Melee: 1.5 m (5 ft)'
---

# Sting (Cursed Imp)

> For the version used by regular Imps, see [Sting (Imp)](sting-imp.md).

**Sting** is a class action used by the [Cursed Imp](../../creatures/cursed-imp.md). It is a bite attack that can potentially deal extra [Poison](../../core-rules/damage-types/poison.md) damage on a failed saving throw.

## Description

Bite a target.

Deals 1d4 + Dexterity Modifier [Piercing](../../core-rules/damage-types/piercing.md) damage and possibly deals an additional 1d4 [Poison](../../core-rules/damage-types/poison.md) damage.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Damage: 5~28 + modifiers**: 1d4 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 4d6 [Poison](../../core-rules/damage-types/poison.md) (On a failed Constitution saving throw)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 11) (On Save: Target takes no additional Poison damage.)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_LOW_PlagueShip_Sting_Imp`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## How to learn

Used by creatures: [Cursed Imp](../../creatures/cursed-imp.md)

## Bugs

The description is incorrect, as it is inherited from the basic [Sting](sting-imp.md) used by most imps but was not modified to show the increase in Poison damage
