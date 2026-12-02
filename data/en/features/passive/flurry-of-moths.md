---
id: flurry-of-moths
title_en: Flurry of Moths
section: features/passive
source_url: https://bg3.wiki/wiki/Flurry_of_Moths
source_revision: 432569
source_lastmod: '2026-11-28T13:27:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passives that gain benefits at higher levels
- Class features
- Passive features
- Patch 8 content
uids:
- Swarmkeeper_Moth
- Interrupt_GatheredSwarm_Moth_Attack
- Interrupt_GatheredSwarm_Moth_Blind
- Interrupt_GatheredSwarm_Moth_Teleport
properties:
  _: 'Recharge: Per turn'
---

# Flurry of Moths

**Flurry of Moths** is passive feature available to [Swarmkeepers](../../classes/subclasses/swarmkeeper.md). It turns the Gathered Swarm into moths that deal [Psychic](../../core-rules/damage-types/psychic.md) damage and can blind enemies. This feature can be switched out at level up.

## Description

You gain a swarm of moths that fights on your side. Once per round, the swarm can assist you in one of three ways after you attack an enemy: it can attack and deal additional [Psychic](../../core-rules/damage-types/psychic.md) damage, [Blind](../../conditions/blinded.md) your enemy, or teleport you to a safer location.

## Properties

- **Details**

- Recharge: Per turn

## At higher levels

At level 11, [Mighty Swarm](mighty-swarm.md) upgrades the Flurry of Moths option to [Mighty Flurry of Moths](mighty-flurry-of-moths.md).

## Technical details

UID

`Swarmkeeper_Moth`

Property flags: Highlighted

Boost context: `OnCreate`

Stats functor context: `OnCreate`

## Reaction: Flurry of Moths: Attack

[Flurry of Moths: Attack](https://bg3.wiki/wiki/Flurry_of_Moths:_Attack)

Use your swarm to attack the same target and deal 1d6 [Psychic](../../core-rules/damage-types/psychic.md) damage.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Moth_Attack`

## Reaction: Flurry of Moths: Blinding Swarm

[Flurry of Moths: Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Blinding_Swarm)

Use your swarm to [Blind](../../conditions/blinded.md) your target.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Moth_Blind`

## Reaction: Flurry of Moths: Teleport

[Flurry of Moths: Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Teleport)

Use your swarm to [Teleport](https://bg3.wiki/wiki/Flurry_of_Moths:_Teleport_(class_action)) you to a new location.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Moth_Teleport`

## How to learn

Classes:

- Class level 3: [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)

## Notes

- The different swarm options all share a cooldown. Only one of them can be used in a single round.
