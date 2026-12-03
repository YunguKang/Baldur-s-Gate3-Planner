---
id: slam-animate-dead-zombie
title_en: Slam (Animate Dead Zombie)
section: features/actions
source_url: https://bg3.wiki/wiki/Slam_(Animate_Dead_Zombie)
source_revision: 423271
source_lastmod: '2026-11-28T13:28:43Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Melee unarmed attacks
- Actions
- Sources of Bludgeoning damage
uids:
- Target_Slam_Zombie_AnimateDead
properties:
  Cost: Action
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Bludgeoning
  Details:
  - Melee Unarmed Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# Slam (Animate Dead Zombie)

> This article is about the version of the attack used by zombies summoned by Animate Dead. For the weaker version used by normal zombies, see [Slam (Zombie)](slam-zombie.md). For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is a the basic attack used by zombies reanimated with [Animate Dead](../../spells/level-3/animate-dead.md) or [Fungal Infestation](fungal-infestation.md) which hits the target for bludgeoning damage and possibly infects it with the [Crawling Gnaw](../../conditions/crawling-gnaw.md), a disease that can spawn new zombies if the target dies.

## Description

Hit a target with your bare fists and infect it with the [Crawling Gnaw](../../conditions/crawling-gnaw.md).

Constructs, elementals, oozes, plants, undead, and members of your adventuring party can't be infected.

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](../../core-rules/abilities/strength.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)
- **Details**
  - Melee Unarmed [Attack Roll](../../core-rules/attacks.md)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Slam_Zombie_AnimateDead`

Spell flags

DisableBlood, [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md)

## Condition: Crawling Gnaw

**[Crawling Gnaw](../../conditions/crawling-gnaw.md)**

Duration: 1 turn

- Target is inflicted with zombie mucus. If the affected entity dies before the infection wears off, it will temporarily rise as a [Newborn Zombie](../../conditions/newborn-zombie.md).
- Newborn Zombies are statistically the same as the Summoned Zombie, except that they only have 10 [Hit Points](../../core-rules/hit-points.md), and they have the condition [Newborn Zombie](../../conditions/newborn-zombie.md), causing them to take 1 [Necrotic](../../core-rules/damage-types/necrotic.md) damage per turn.
- Newborn Zombies will follow the original Summoned Zombie.

## How to learn

Used by creatures: [Fungal Zombie](../../creatures/fungal-zombie.md) and [Zombie (Animate Dead)](../../creatures/zombie-animate-dead.md)
