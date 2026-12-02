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

> This article is about the version of the attack used by zombies summoned by Animate Dead. For the weaker version used by normal zombies, see [Slam (Zombie)](https://bg3.wiki/wiki/Slam_(Zombie)). For other uses, see [Slam (disambiguation)](https://bg3.wiki/wiki/Slam_(disambiguation)).

**Slam** is a the basic attack used by zombies reanimated with [Animate Dead](https://bg3.wiki/wiki/Animate_Dead) or [Fungal Infestation](https://bg3.wiki/wiki/Fungal_Infestation) which hits the target for bludgeoning damage and possibly infects it with the [Crawling Gnaw](https://bg3.wiki/wiki/Crawling_Gnaw), a disease that can spawn new zombies if the target dies.

## Description

Hit a target with your bare fists and infect it with the [Crawling Gnaw](https://bg3.wiki/wiki/Crawling_Gnaw).

Constructs, elementals, oozes, plants, undead, and members of your adventuring party can't be infected.

## Properties

- **Cost**: [Action](https://bg3.wiki/wiki/Resources#Action)
- **Damage: 2~12 + modifiers**: 2d6 + [Strength modifier](https://bg3.wiki/wiki/Strength#Strength_modifier_chart) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)
- **Details**
  - Melee Unarmed [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - Melee: 1.5 m (5 ft)

## Technical details

UID

`Target_Slam_Zombie_AnimateDead`

Spell flags

DisableBlood, [IsAttack](https://bg3.wiki/wiki/IsAttack_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag))

## Condition: Crawling Gnaw

**[Crawling Gnaw](https://bg3.wiki/wiki/Crawling_Gnaw)**

Duration: 1 turn

- Target is inflicted with zombie mucus. If the affected entity dies before the infection wears off, it will temporarily rise as a [Newborn Zombie](https://bg3.wiki/wiki/Newborn_Zombie).
- Newborn Zombies are statistically the same as the Summoned Zombie, except that they only have 10 [Hit Points](https://bg3.wiki/wiki/Hit_Points), and they have the condition [Newborn Zombie](https://bg3.wiki/wiki/Newborn_Zombie), causing them to take 1 [Necrotic](https://bg3.wiki/wiki/Necrotic) damage per turn.
- Newborn Zombies will follow the original Summoned Zombie.

## How to learn

Used by creatures: [Fungal Zombie](https://bg3.wiki/wiki/Fungal_Zombie) and [Zombie (Animate Dead)](https://bg3.wiki/wiki/Zombie_(Animate_Dead))
