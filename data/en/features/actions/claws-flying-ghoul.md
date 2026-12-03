---
id: claws-flying-ghoul
title_en: Claws (Flying Ghoul)
section: features/actions
source_url: https://bg3.wiki/wiki/Claws_(Flying_Ghoul)
source_revision: 417110
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Constitution saving throws
- Actions
- Sources of Slashing damage
uids:
- Target_Claws_Ghoul_Flying
- Target_Claws_AnimateDead_Ghoul
properties:
  Cost: Action
  'Damage: 3~18 + modifiers': 3d6 + Strength modifier Slashing
  Details:
  - Attack Roll
  - CON Save (DC 10)
  - 'Melee: 1.5 m (5 ft)'
---

# Claws (Flying Ghoul)

> This article is about the version of the ability used by Flying Ghouls. For other uses, see [Claws (disambiguation)](https://bg3.wiki/wiki/Claws_(disambiguation)).

**Claws** is a class action commonly used by [Winged Horrors](../../creatures/winged-horror.md) and [Flying Ghouls](../../creatures/flying-ghoul-creature.md). This ability is a stronger version of the regular claw ability used by normal ghouls.

## Description

An affected creature can lash out with deadly claws and possibly [Paralyse](../../conditions/paralysed.md) the target.

Elves and undead cannot be Paralysed by this attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~18 + modifiers**: 3d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10)
  - Melee: 1.5 m (5 ft)

## Technical details

UIDs

`Target_Claws_Ghoul_Flying`

`Target_Claws_AnimateDead_Ghoul`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 10)

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Winged Horror](../../creatures/winged-horror.md) and [Flying Ghoul](https://bg3.wiki/wiki/Flying_Ghoul)
