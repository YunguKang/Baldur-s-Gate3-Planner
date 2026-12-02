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

**Multiattack** is an attack used by [Water Elementals](https://bg3.wiki/wiki/Water_Elemental). It allows them to attack a target twice, dealing double damage on targets that are [Chilled](https://bg3.wiki/wiki/Chilled).

## Description

Descend on a creature to buffet it with your hardy aqueous fists.

[Chilled](https://bg3.wiki/wiki/Chilled) targets take double damage.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 8~32 + modifiers**: 2d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 2d4 [Cold](https://bg3.wiki/wiki/Cold)+ 2d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 2d4 [Cold](https://bg3.wiki/wiki/Cold)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

Against [Chilled](https://bg3.wiki/wiki/Chilled) targets, the damage dice are doubled to:

Damage: 16~64 + modifiers4d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 4d4 [Cold](https://bg3.wiki/wiki/Cold)+ 4d4 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)+ 4d4 [Cold](https://bg3.wiki/wiki/Cold)

## Technical details

UID

`Target_Multiattack_Elemental_Water`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## How to learn

Used by creatures: [Water Elemental](https://bg3.wiki/wiki/Water_Elemental)

## Notes

- [Chilled](https://bg3.wiki/wiki/Chilled) imposes [vulnerability](https://bg3.wiki/wiki/Vulnerability) to [Cold](https://bg3.wiki/wiki/Cold) damage, so not only are the number of damage dice doubled by the attack itself, the cold damage values get doubled again from the vulnerability.
- Assuming both attacks hit, this multiattack will deal on average 68 damage to [Chilled](https://bg3.wiki/wiki/Chilled) targets when accounting for the vulnerability and doubled damage dice.
