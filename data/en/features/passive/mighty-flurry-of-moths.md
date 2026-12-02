---
id: mighty-flurry-of-moths
title_en: Mighty Flurry of Moths
section: features/passive
source_url: https://bg3.wiki/wiki/Mighty_Flurry_of_Moths
source_revision: 420960
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
- Patch 8 content
uids:
- Swarmkeeper_Moth_Mighty
- Interrupt_GatheredSwarm_Moth_Attack
- Interrupt_GatheredSwarm_Moth_Slow
- Interrupt_GatheredSwarm_Moth_BoostedTeleport
properties:
  _: 'Recharge: Per turn'
---

# Mighty Flurry of Moths

**Mighty Flurry of Moths** is passive feature available to [Swarmkeepers](../../classes/subclasses/swarmkeeper.md). It turns the Gathered Swarm into moths that deal [Psychic](../../core-rules/damage-types/psychic.md) damage and can blind enemies. This feature can be switched out at level up.

## Description

You gain a mighty swarm of moths that fights on your side. Once per round, the swarm can assist you in one of three ways after you attack an enemy: it can attack and deal additional [Psychic](../../core-rules/damage-types/psychic.md) damage, [Blind](../../conditions/blinded.md) and [Slow](../../conditions/slowed.md) your enemy, or teleport you to a safer location.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`Swarmkeeper_Moth_Mighty`

## Reaction: Flurry of Moths: Attack

[Flurry of Moths: Attack](https://bg3.wiki/wiki/Flurry_of_Moths:_Attack)

Use your swarm to attack the same target and deal 1d6 [Psychic](../../core-rules/damage-types/psychic.md) damage.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Moth_Attack`

## Reaction: Flurry of Moths: Mighty Blinding Swarm

[Flurry of Moths: Mighty Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Blinding_Swarm)

Use your swarm to [Blind](../../conditions/blinded.md) and [Slow](../../conditions/slowed.md) your target.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Moth_Slow`

## Reaction: Flurry of Moths: Mighty Teleport

[Flurry of Moths: Mighty Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Teleport)

Use your swarm to [Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Teleport_(class_action)) you to a new location within 5 m (17 ft) and gain a temporary +2 bonus to your [Armour Class](../../core-rules/armour-class.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Moth_BoostedTeleport`

## How to learn

Classes:

- Class level 11: [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)

## Notes

- The different swarm options all share a cooldown. Only one of them can be used in a single round.
