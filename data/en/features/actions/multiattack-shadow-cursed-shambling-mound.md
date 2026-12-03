---
id: multiattack-shadow-cursed-shambling-mound
title_en: Multiattack (Shadow-Cursed Shambling Mound)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Shadow-Cursed_Shambling_Mound)
source_revision: 421170
source_lastmod: '2026-11-28T13:27:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Necrotic damage
uids:
- Target_Multiattack_ShadowMound
properties:
  Cost: Action
  'Damage: 6~40 + modifiers': 2d8 + Strength modifier Bludgeoning + 1d4 Necrotic + 2d8 + Strength modifier Bludgeoning + 1d4 Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Shadow-Cursed Shambling Mound)

> This article is about the Multiattack action used by the Shadow-Cursed Shambling Mound. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an action available to the [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md) that allows it to make a sequence of two attacks which can entangle the target.

## Description

Aim two attacks at a target. If both hit, the target becomes [Entangled](../../conditions/entangled.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~40 + modifiers**: 2d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md)+ 2d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 1d4 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_ShadowMound`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Entangled

**[Entangled](../../conditions/entangled.md)**

Duration: 3 turns

- Cannot move.
- [Attack Rolls](../../core-rules/attacks.md) against the creature have [Advantage](../../core-rules/advantage.md), while the creature's Attack Rolls and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) have [Disadvantage](../../core-rules/advantage.md).

## How to learn

Used by creatures: [Shadow-Cursed Shambling Mound](../../creatures/shadow-cursed-shambling-mound.md)
