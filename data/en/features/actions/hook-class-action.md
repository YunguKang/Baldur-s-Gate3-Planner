---
id: hook-class-action
title_en: Hook (class action)
section: features/actions
source_url: https://bg3.wiki/wiki/Hook_(class_action)
source_revision: 419575
source_lastmod: '2026-11-28T13:27:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Class actions
- Constitution saving throws
- Melee unarmed attacks
- Actions
- Sources of Piercing damage
- Actions that push or pull
uids:
- Target_Hook
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': 2d6 + Strength or Dexterity modifier Piercing
  Details:
  - Melee Unarmed Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - 'Pushes: 2 m (7 ft)'
---

# Hook (class action)

> This article is about the attack used by Hook Horrors. For the alchemical ingredient, see [Hook](../../items/other/hook.md).

**Hook** is a the basic attack used by [Hook Horrors](https://bg3.wiki/wiki/Hook_Horror) which can push targets back and possibly inflict [Bleeding](../../conditions/bleeding.md).

## Description

Lash out at a target to push it back 2 m (7 ft) and possibly make it [Bleed](../../conditions/bleeding.md).

The target can't be pushed if it is Large or Huge in size.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength or Dexterity modifier](../../equipment/weapon-properties/finesse.md) [Piercing](../../core-rules/damage-types/piercing.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)
  - Pushes: 2 m (7 ft)

## Technical details

UID

`Target_Hook`

Spell flags

[AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Bleeding

**[Bleeding](../../conditions/bleeding.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Takes 2 [Slashing](../../core-rules/damage-types/slashing.md)[DRS](../../core-rules/damage-mechanics.md) damage at the start of each turn and has [Disadvantage](../../core-rules/advantage.md) on [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md).
- Removed by healing.

## How to learn

Used by creatures: [Hook Horror](https://bg3.wiki/wiki/Hook_Horror)
