---
id: claws-ghoul
title_en: Claws (Ghoul)
section: features/actions
source_url: https://bg3.wiki/wiki/Claws_(Ghoul)
source_revision: 440807
source_lastmod: '2026-11-28T13:26:34Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Constitution saving throws
- Actions
- Sources of Slashing damage
uids:
- Target_Claws_Ghoul
properties:
  Cost: Action
  'Damage: 2~8 + modifiers': 2d4 + Strength modifier Slashing
  Details:
  - Attack Roll
  - CON Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Claws (Ghoul)

> This article is about the version of the ability used by most Ghouls. For the version used by flying ghouls, see [Claws (Flying Ghoul)](claws-flying-ghoul.md). For other uses, see [Claws (disambiguation)](https://bg3.wiki/wiki/Claws_(disambiguation)).

**Claws** is a class action commonly used by [Ghouls](../../creatures/ghoul-creature.md). It is an unarmed melee attack that deals [Slashing](../../core-rules/damage-types/slashing.md) damage and potentially paralyses the target.

## Description

Lash out with deadly claws and possibly [Paralyse](../../conditions/paralysed.md) the target.

Elves and undead cannot be Paralysed by this attack.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~8 + modifiers**: 2d4 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - [CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Claws_Ghoul`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Used by creatures: [Benji](../../creatures/benji.md), [Carpal](../../creatures/carpal.md), [Ghoul](../../races/ghoul.md), [Ghoul Medic](../../creatures/ghoul-medic.md), [Ghoul Scout](../../creatures/ghoul-scout.md), [Hamate](../../creatures/hamate.md), [Ligus](../../creatures/ligus.md), [Nere (Zombie)](https://bg3.wiki/wiki/Nere_(Zombie)), and [Rectus](../../creatures/rectus.md)
