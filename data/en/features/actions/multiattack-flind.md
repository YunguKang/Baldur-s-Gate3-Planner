---
id: multiattack-flind
title_en: Multiattack (Flind)
section: features/actions
source_url: https://bg3.wiki/wiki/Multiattack_(Flind)
source_revision: 421154
source_lastmod: '2026-11-28T13:27:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee weapon attacks
- Actions
- Sources of Psychic damage
uids:
- Target_Multiattack_Gnoll_Flind_Melee
properties:
  Cost: Action
  'Damage: 3~30': Normal weapon damage + Normal weapon damage + 3d10 Psychic + Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Multiattack (Flind)

> This article is about the melee Multiattack action used by Flind. For the version used by normal Gnolls, see [Multiattack (Gnoll)](multiattack-gnoll.md). For the ranged Multiattack used by Flind, see [Multiattack (Ranged)](multiattack-ranged.md). For other uses, see [Multiattack (disambiguation)](https://bg3.wiki/wiki/Multiattack_(disambiguation)).

**Multiattack** is a class action that allows [Flind](../../creatures/flind.md) to hit an enemy three times with different flails after entering a [Frenzied Fury](../../conditions/frenzied-fury-condition.md) beginning with [Seething Fury](seething-fury.md).

## Description

Aim one [Flail of Madness](flail-of-madness.md), one [Flail of Pain](flail-of-pain.md), and one [Flail of Paralysis](flail-of-paralysis.md) at a target.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~30**: Normal weapon damage + Normal weapon damage+ 3d10 [Psychic](../../core-rules/damage-types/psychic.md) + Normal weapon damage
- **Details**
  - Melee Weapon [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Multiattack_Gnoll_Flind_Melee`

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Madness

**[Madness](../../conditions/madness.md)**

Duration: 1 turn

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- [Hostile](../../core-rules/hostile.md) to everyone in the vicinity.

## Condition: Paralysed

**[Paralysed](../../conditions/paralysed.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md).
- Attacks against the entity are always [critical hits](../../core-rules/critical-hit.md) if the attacker is within 3 m (10 ft).
- Attack rolls against the entity have [Advantage](../../core-rules/advantage.md).
- Affected entity automatically fails all [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Granted by spells:

- [Seething Fury](seething-fury.md)

Used by creatures: [Flind](../../creatures/flind.md)
