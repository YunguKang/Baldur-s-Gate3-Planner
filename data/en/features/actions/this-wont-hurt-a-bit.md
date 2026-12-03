---
id: this-wont-hurt-a-bit
title_en: This Won't Hurt A Bit
section: features/actions
source_url: https://bg3.wiki/wiki/This_Won't_Hurt_A_Bit
source_revision: 377303
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Piercing damage
uids:
- Target_SurgeryAttack_Syringe_Surgeon
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 8d8 + Dexterity modifier Piercing
  Details:
  - 'DEX Save (DC 18) (On Save: Target still takes half damage.)'
  - 'Range: 2.5 m (8 ft)'
---

# This Won't Hurt A Bit

**This Won't Hurt A Bit** is one of [Malus Thorm](../../creatures/malus-thorm.md)'s class actions that allows him to inject a target with a [syringe](../../equipment/weapons/syringe.md). He must have his [assistant](https://bg3.wiki/wiki/Sister_Anya) hand him the tool first.

## Description

Jab a foe with a syringe and [Poison](../../conditions/poisoned.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~64 + modifiers**: 8d8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Target still takes half damage.)
  - Range: 2.5 m (8 ft)

## Technical details

UID

`Target_SurgeryAttack_Syringe_Surgeon`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Poisoned

**[Poisoned](../../conditions/poisoned.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)

- Suffers [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md) and [Ability Checks](../../core-rules/abilities.md).

## How to learn

Granted by spells:

- [Hand Me My Syringe](hand-me-my-syringe.md)

Used by creatures: [Malus Thorm](../../creatures/malus-thorm.md)
