---
id: blinding-ambush-melee
title_en: Blinding Ambush (melee)
section: features/actions
source_url: https://bg3.wiki/wiki/Blinding_Ambush_(melee)
source_revision: 416563
source_lastmod: '2026-11-28T13:27:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Honour mode
- Weapon actions
- Constitution saving throws
- Melee weapon attacks
- Sources of Radiant damage
- Reactions
- Legendary actions
uids:
- Target_SHA_Orthon_BlindingPursuit_Melee
- Interrupt_SHA_Orthon_BlindingPursuit_Melee
properties:
  Details:
  - 'Melee Weapon Attack Roll (On Miss: Targets still take half damage)'
  - CON Save (Spell save DC)
  - 'Range: 3 m (10 ft)'
  - 'Recharge: Per turn'
---

# Blinding Ambush (melee)

This page is about content exclusive to [Honour mode](../../core-rules/difficulty.md).

**Blinding Ambush** is a [legendary action](../../unsorted/legendary-actions.md) used by [Yurgir](https://bg3.wiki/wiki/Yurgir) when a target marked by [Watchful Hunt](https://bg3.wiki/wiki/Watchful_Hunt) attacks or casts a spell. It is a melee attack that deals radiant damage and possibly blinds the marked target. Yurgir also has a [ranged variant](https://bg3.wiki/wiki/Blinding_Ambush_(ranged)) of this attack.

## Description

Try to [Blind](../../conditions/blinded.md) a [Hunted](https://bg3.wiki/wiki/Hunted) creature before it attacks or casts a spell against you.

## Properties

Damage: 5~505d10 [Radiant](../../core-rules/damage-types/radiant.md)

- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md) (On Miss: Targets still take half damage)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Range: 3 m (10 ft)
  - Recharge: Per turn

## Technical details

UIDs

`Target_SHA_Orthon_BlindingPursuit_Melee`

Actual attack

`Interrupt_SHA_Orthon_BlindingPursuit_Melee`

Reaction which triggers the attack

Spell flags

[IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), IsDefaultWeaponAction, [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Used by creatures: [Yurgir](https://bg3.wiki/wiki/Yurgir)

## Notes

- Unlike the ranged version, the melee version has a save for the [Blinded](../../conditions/blinded.md) effect.
