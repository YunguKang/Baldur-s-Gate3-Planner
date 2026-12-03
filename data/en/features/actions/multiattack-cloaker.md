---
id: multiattack-cloaker
title_en: Multiattack (Cloaker)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Cloaker)
source_revision: 421147
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
- Sources of Slashing damage
uids:
- Target_Multiattack_Cloaker
properties:
  Cost: Action
  'Damage: 6~42 + modifiers': 3d6 + Strength modifier Piercing + 3d8 + Strength modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Range: 2 m (7 ft)'
  - 'Targets: Frightened target'
  - 'Recharge: Per turn'
---

# Multiattack (Cloaker)

> This article is about the Multiattack action used by Cloakers. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an attack available to [Cloakers](https://bg3.wiki/wiki/Cloaker) that allows them to perform a quick sequence of attacks against a frightened target.

## Description

Aim multiple attacks at a target that cause [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds) and [Bleeding](https://bg3.wiki/wiki/Bleeding).

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 6~42 + modifiers**: 3d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Piercing](https://bg3.wiki/wiki/Piercing)+ 3d8 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Slashing](https://bg3.wiki/wiki/Slashing)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Range: 2 m (7 ft)
  - Targets: [Frightened](https://bg3.wiki/wiki/Frightened) target
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Cloaker`

Spell flags

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Gaping Wounds

**[Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds)**

Duration: 5 turns

- Successful attacks against the creature deal an additional 2 [Piercing](https://bg3.wiki/wiki/Piercing) damage.
- Removed by healing.

## Condition: Bleeding

**[Bleeding](https://bg3.wiki/wiki/Bleeding)**

Duration: 5 turns

- Takes 2 [Slashing](https://bg3.wiki/wiki/Slashing)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage at the start of each turn and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Removed by healing.

## How to learn

Used by creatures: [Cloaker](https://bg3.wiki/wiki/Cloaker)

## Notes

- The first attack in the sequence inflicts [Bleeding](https://bg3.wiki/wiki/Bleeding) and the second attack inflicts [Gaping Wounds](https://bg3.wiki/wiki/Gaping_Wounds). There are no saving throws for either effect.
