---
id: slam-grease-elemental
title_en: Slam (Grease Elemental)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Grease_Elemental)
source_revision: 423277
source_lastmod: '2026-11-28T13:28:21Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_LOW_GreaseWizard_Elemental_Slam
properties:
  Cost: Action
  'Damage: 4~32 + modifiers': 4d8 + Strength or Dexterity modifier Bludgeoning
  Details:
  - 'Melee Unarmed Attack Roll (On Miss: Target still takes 2d8 Bludgeoning.)'
  - 'Melee: 1.5 m (5 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Grease'
---

# Slam (Grease Elemental)

> This article is about the version of the attack used by Grease Elementals. For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is a class action available to [Grease Elementals](../../creatures/grease-elemental.md) that deals melee bludgeoning damage.

## Description

Hit a target with your bare fists.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~32 + modifiers**: 4d8 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md) (On Miss: Target still takes 2d8 [Bludgeoning](../../core-rules/damage-types/bludgeoning.md).)
  - Melee: 1.5 m (5 ft)
  - AoE: 2 m (7 ft) Radius
  - Creates Area: Grease

## Technical details

UID

`Target_LOW_GreaseWizard_Elemental_Slam`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Area: Grease

**[Grease](../../core-rules/surfaces/grease-surface.md)**AoE: 1 m (3 ft) Radius Difficult terrain - [movement speed](../../core-rules/resources.md) is halved and creatures may fall Prone. Flammable. Type: [Surface](../../core-rules/areas.md) Condition: Prone **[Prone](../../conditions/prone.md)**Duration: 1 turn[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md)) • Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).<br>• Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.<br>• A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.<br>• Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).<br>• If a creatures falls Prone on its turn, the turn immediately ends. Condition: Difficult Terrain **[Difficult Terrain](../../conditions/difficult-terrain.md)**Duration: Whilst on surface • [Movement Speed](../../core-rules/resources.md) halved

## How to learn

Used by creatures: [Grease Elemental](../../creatures/grease-elemental.md)
