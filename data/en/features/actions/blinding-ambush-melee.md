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

**Blinding Ambush** is a [legendary action](../honour-mode/legendary-actions.md) used by [Yurgir](../../creatures/yurgir.md) when a target marked by [Watchful Hunt](watchful-hunt.md) attacks or casts a spell. It is a melee attack that deals radiant damage and possibly blinds the marked target. Yurgir also has a [ranged variant](blinding-ambush-ranged.md) of this attack.

## Description

Try to [Blind](../../conditions/blinded.md) a [Hunted](../../conditions/hunted.md) creature before it attacks or casts a spell against you.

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

[IsAttack](../../spells/technical/isattack-spell-flag.md), IsDefaultWeaponAction, [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Used by creatures: [Yurgir](../../creatures/yurgir.md)

## Notes

- Unlike the ranged version, the melee version has a save for the [Blinded](../../conditions/blinded.md) effect.
