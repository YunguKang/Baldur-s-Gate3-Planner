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

**Multiattack** is an attack available to [Cloakers](../../races/cloaker.md) that allows them to perform a quick sequence of attacks against a frightened target.

## Description

Aim multiple attacks at a target that cause [Gaping Wounds](../../conditions/gaping-wounds.md) and [Bleeding](../../conditions/bleeding.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 6~42 + modifiers**: 3d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 3d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Range: 2 m (7 ft)
  - Targets: [Frightened](../../conditions/frightened.md) target
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Cloaker`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Gaping Wounds

**[Gaping Wounds](../../conditions/gaping-wounds.md)**

Duration: 5 turns

- Successful attacks against the creature deal an additional 2 [Piercing](../../core-rules/damage-types/piercing.md) damage.
- Removed by healing.

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 5 turns

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Used by creatures: [Cloaker](../../races/cloaker.md)

## Notes

- The first attack in the sequence inflicts [Bleeding](../../conditions/bleeding.md) and the second attack inflicts [Gaping Wounds](../../conditions/gaping-wounds.md). There are no saving throws for either effect.
