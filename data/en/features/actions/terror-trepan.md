---
id: terror-trepan
title_en: Terror Trepan
section: features/actions
source_url: https://bg3.wiki/wiki/Terror_Trepan
source_revision: 377295
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Constitution saving throws
- Actions
- Sources of Piercing damage
uids:
- Target_SurgeryAttack_Trepan_Surgeon
properties:
  Cost: Action
  'Damage: 8~80 + modifiers': 8d10 + Dexterity modifier Piercing
  Details:
  - 'CON Save (DC 18) (On Save: Target still takes half damage.)'
  - 'Range: 2.5 m (8 ft)'
  - 'Recharge: Per turn'
---

# Terror Trepan

**Terror Trepan** is one of [Malus Thorm](../../creatures/malus-thorm.md)'s class actions that allows him to attack his target's brain, dealing damage and [Frightening](../../conditions/frightened.md) them. Malus must have his [assistant](https://bg3.wiki/wiki/Sister_Vanessa) hand him the trepan first.

## Description

Bore into a foe's brain and [Frighten](../../conditions/frightened.md) them.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~80 + modifiers**: 8d10 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Target still takes half damage.)
  - Range: 2.5 m (8 ft)
  - Recharge: Per turn

## Technical details

UID

`Target_SurgeryAttack_Trepan_Surgeon`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Frightened

**[Frightened](../../conditions/frightened.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)

- Cannot move. Frightened entities also have [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Attack Rolls](../../core-rules/attacks.md).

## How to learn

Granted by spells:

- [Hand Me My Trepan](hand-me-my-trepan.md)

Used by creatures: [Malus Thorm](../../creatures/malus-thorm.md)
