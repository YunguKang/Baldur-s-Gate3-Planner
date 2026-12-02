---
id: mighty-legion-of-bees
title_en: Mighty Legion of Bees
section: features/passive
source_url: https://bg3.wiki/wiki/Mighty_Legion_of_Bees
source_revision: 433034
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
- Patch 8 content
uids:
- Swarmkeeper_Bee_Mighty
- Interrupt_GatheredSwarm_Bee_Attack
- Interrupt_GatheredSwarm_Bee_Prone
- Interrupt_GatheredSwarm_Bee_Knockback
properties:
  _: 'Recharge: Per turn'
---

# Mighty Legion of Bees

**Mighty Legion of Bees** is passive feature available to [Swarmkeepers](../../classes/subclasses/swarmkeeper.md). It turns the Gathered Swarm into bees that deal [Piercing](../../core-rules/damage-types/piercing.md) damage and can push enemies away. This feature can be switched out at level up.

## Description

You gain a mighty swarm of bees that fights on your side. Once per round, the swarm can assist you in one of three ways after you attack an enemy: it can attack and deal additional [Piercing](../../core-rules/damage-types/piercing.md) damage, push the enemy away from you, or teleport you to a safer location.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`Swarmkeeper_Bee_Mighty`

Property flags: Highlighted

Boost context: `OnCreate`

## Reaction: Legion of Bees: Attack

[Legion of Bees: Attack](https://bg3.wiki/wiki/Legion_of_Bees:_Attack)

Use your swarm to attack the same target and deal 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Bee_Attack`

## Reaction: Legion of Bees: Mighty Knockback

[Legion of Bees: Mighty Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Knockback)

Use your swarm to push your target back 5 m (17 ft) and knock them [Prone](../../conditions/prone.md).

- Recharge: Per turn
- UID `Interrupt_GatheredSwarm_Bee_Prone`

## Reaction: Legion of Bees: Mighty Teleport

[Legion of Bees: Mighty Teleport](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Teleport)

Use your swarm to [Teleport](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Teleport_(class_action)) you to a new location.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Bee_Knockback`

## How to learn

Classes:

- Class level 11: [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)

## Notes

- The different swarm options all share a cooldown. Only one of them can be used in a single round.
