---
id: slam-brewer-zombie-tactician
title_en: Slam (Brewer Zombie, tactician)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Brewer_Zombie,_tactician)
source_revision: 423274
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
- Sources of Necrotic damage
uids:
- Target_TWN_Slam_Zombie_Brewer_Hardcore
properties:
  Cost: Action
  'Damage: 3~24 + modifiers': 1d8 + Strength modifier Bludgeoning + 2d8 Necrotic
  Details:
  - Melee Unarmed Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
---

# Slam (Brewer Zombie, tactician)

> This article is about the version of the attack used by zombies in The Waning Moon in Tactician difficulty. For the weaker version used in Balanced difficulty and below, see [Slam (Brewer Zombie)](slam-brewer-zombie.md). For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is the basic attack used by [zombies](../../races/zombie.md) in [The Waning Moon](../../locations/the-waning-moon.md). It is an unarmed melee attack that deals additional necrotic damage and knocks the target prone. This is a Tactician difficulty version of the [basic version](slam-brewer-zombie.md).

## Description

Hit a target with your bare fists, possibly sending them [Prone](../../conditions/prone.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 3~24 + modifiers**: 1d8 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)+ 2d8 [Necrotic](../../core-rules/damage-types/necrotic.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - [STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_TWN_Slam_Zombie_Brewer_Hardcore`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Used by creatures: [Blighted Actor](../../creatures/blighted-actor.md), [Blighted Barman](../../creatures/blighted-barman.md), [Blighted Patron](../../creatures/blighted-patron.md), and [Blighted Troubador](../../creatures/blighted-troubador.md)
