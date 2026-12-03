---
id: multiattack-malus-thorm
title_en: Multiattack (Malus Thorm)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Malus_Thorm)
source_revision: 410962
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Slashing damage
uids:
- Target_Multiattack_Surgeon
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 4d8 + Dexterity modifier Slashing + 4d8 + Dexterity modifier Slashing
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Per turn'
---

# Multiattack (Malus Thorm)

> This article is about the Multiattack action used by Malus Thorm. For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is an attack available to [Malus Thorm](../../creatures/malus-thorm.md) that lets him strike a target twice. This attack is only available once Malus Thorm has been reduced to 40% hit points or less, or 70% on tactician [difficulty](../../core-rules/difficulty.md) or higher.

## Description

Aim multiple attacks at a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~64 + modifiers**: 4d8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Slashing](../../core-rules/damage-types/slashing.md)+ 4d8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_Multiattack_Surgeon`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Granted by features:

- [Multiattack: Wounded](../passive/multiattack-wounded-malus-thorm.md)

Used by creatures: [Malus Thorm](../../creatures/malus-thorm.md)

## Notes

- Malus Thorm only uses this attack so long as he is not wielding one of his surgical tools granted by [Request Surgical Instrument](request-surgical-instrument.md).
- Malus Thorm's [character template](https://bg3.norbyte.dev/search?q=name%3AS_TWN_Hospital_Surgeon) defines two copies of `Target_Multiattack_Surgeon` which are enabled/disabled based on the `NPC_LOADOUT_HARD` rule modifier; this is how the different HP thresholds between difficulty levels are implemented.
