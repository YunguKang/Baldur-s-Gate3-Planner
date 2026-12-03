---
id: claws-harpy
title_en: Claws (Harpy)
section: features/actions
source_url: https://bg3.wiki/wiki/Claws_(Harpy)
source_revision: 441049
source_lastmod: '2026-11-28T13:27:31Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Slashing damage
- Bugs
uids:
- Target_Claws_Harpy
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Slashing
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Claws (Harpy)

> This article is about the version of the ability used by harpies. For other uses, see [Claws (disambiguation)](https://bg3.wiki/wiki/Claws_(disambiguation)).

**Claws** is the basic attack available to [harpies](../../creatures/harpy-creature.md). It is an unarmed melee attack that deals slashing damage to the target.

## Description

Lash out with deadly claws.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Slashing](../../core-rules/damage-types/slashing.md)
- **Details**
  - [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Claws_Harpy`

Spell flags

[IsAttack](../../spells/technical/isattack-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## How to learn

Used by creatures: [Harpy](../../races/harpy.md)

## Bugs

- Due to how [Luring Song](luring-song.md) is coded, harpies cannot use this attack against any target that was in the Luring Song's radius when it was applied, regardless of whether the target saves against the effect or not, as long as the song continues. They can only use [Multiattack](multiattack-harpy.md) against such targets.
