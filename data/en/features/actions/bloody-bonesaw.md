---
id: bloody-bonesaw
title_en: Bloody Bonesaw
section: features/actions
source_url: https://bg3.wiki/wiki/Bloody_Bonesaw
source_revision: 286472
source_lastmod: '2026-11-28T13:26:17Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions
- Sources of Slashing damage
uids:
- Target_SurgeryAttack_Bonesaw_Surgeon
properties:
  Cost: Action
  'Damage: 8~64 + modifiers': 8d8 + Dexterity modifier Slashing
  Details:
  - 'DEX Save (DC 18) (On Save: Target still takes half damage.)'
  - 'Range: 2.5 m (8 ft)'
---

# Bloody Bonesaw

**Bloody Bonesaw** is one of [Malus Thorm](../../creatures/malus-thorm.md)'s class actions that allows him to hack at a target with a [Bonesaw](../../equipment/weapons/bonesaw.md). He must have his [assistant](https://bg3.wiki/wiki/Sister_Hunna) hand him the tool first.

## Description

Hack at a target and possibly [Slow](../../conditions/slowed.md) it.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 8~64 + modifiers**: 8d8 + [Dexterity modifier](../../core-rules/abilities/dexterity.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18) (On Save: Target still takes half damage.)
  - Range: 2.5 m (8 ft)

## Technical details

UID

`Target_SurgeryAttack_Bonesaw_Surgeon`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 2 turns

[DEX](../../core-rules/abilities/dexterity.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 18)

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## How to learn

Granted by spells:

- [Hand Me My Saw](hand-me-my-saw.md)

Used by creatures: [Malus Thorm](../../creatures/malus-thorm.md)
