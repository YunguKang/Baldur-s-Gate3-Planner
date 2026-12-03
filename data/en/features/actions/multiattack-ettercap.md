---
id: multiattack-ettercap
title_en: Multiattack (Ettercap)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Ettercap)
source_revision: 440728
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Piercing damage
- Sources of Poison damage
- Sources of Slashing damage
uids:
- Target_Multiattack_Ettercap
- Target_Multiattack_Ettercap_Hardcore
properties:
  Cost: Action
  'Damage: 4~24 + modifiers': 1d8 + Strength modifier Piercing + 1d8 Poison + 2d4 + Strength modifier Slashing
  Details:
  - Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Multiattack (Ettercap)

> This article is about the Multiattack action used by Ettercaps. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is a class action available to [Ettercap (creature)s](../../creatures/ettercap-creature.md) that allows them to perform two rapid claw attacks against creatures caught in webs. In [Tactician](../../core-rules/difficulty.md) difficulty, this can also be used against poisoned targets.

## Description

Aim multiple attacks at an [Enwebbed](../../conditions/enwebbed.md) creature, dealing it grievous harm and possibly [Poisoning](../../conditions/poisoned.md) it.

**Tactician difficulty:**

Aim multiple attacks at an [Enwebbed](../../conditions/enwebbed.md) or [Poisoned](../../conditions/poisoned.md) creature, dealing it grievous harm and possibly [Poisoning](../../conditions/poisoned.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 4~24 + modifiers**: 1d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Piercing](../../core-rules/damage-types/piercing.md)+ 1d8 [Poison](../../core-rules/damage-types/poison.md)+ 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_Multiattack_Ettercap`

Balanced difficulty version

`Target_Multiattack_Ettercap_Hardcore`

Tactician difficulty version

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 10 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Used by creatures: [Ettercap](../../races/ettercap.md)
