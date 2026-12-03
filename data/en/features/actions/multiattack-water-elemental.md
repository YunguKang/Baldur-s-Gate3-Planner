---
id: multiattack-water-elemental
title_en: Multiattack (Water Elemental)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Water_Elemental)
source_revision: 421179
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Cold damage
uids:
- Target_Multiattack_Elemental_Water
properties:
  Cost: Action
  'Damage: 8~32 + modifiers': 2d4 + Strength modifier Bludgeoning + 2d4 Cold + 2d4 + Strength modifier Bludgeoning + 2d4 Cold
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Water Elemental)

> This article is about the Multiattack action used by Water Elementals. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an attack used by [Water Elementals](../../creatures/water-elemental.md). It allows them to attack a target twice, dealing double damage on targets that are [Chilled](../../conditions/chilled.md).

## Description

Descend on a creature to buffet it with your hardy aqueous fists.

[Chilled](../../conditions/chilled.md) targets take double damage.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~32 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 2d4 [Cold](../../core-rules/damage-types/cold.md)+ 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 2d4 [Cold](../../core-rules/damage-types/cold.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

Against [Chilled](../../conditions/chilled.md) targets, the damage dice are doubled to:

Damage: 16~64 + modifiers4d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 4d4 [Cold](../../core-rules/damage-types/cold.md)+ 4d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 4d4 [Cold](../../core-rules/damage-types/cold.md)

## Technical details

UID

`Target_Multiattack_Elemental_Water`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Water Elemental](../../creatures/water-elemental.md)

## Notes

- [Chilled](../../conditions/chilled.md) imposes [vulnerability](../../core-rules/resistances.md) to [Cold](../../core-rules/damage-types/cold.md) damage, so not only are the number of damage dice doubled by the attack itself, the cold damage values get doubled again from the vulnerability.
- Assuming both attacks hit, this multiattack will deal on average 68 damage to [Chilled](../../conditions/chilled.md) targets when accounting for the vulnerability and doubled damage dice.
