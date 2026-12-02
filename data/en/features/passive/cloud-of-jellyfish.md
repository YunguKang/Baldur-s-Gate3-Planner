---
id: cloud-of-jellyfish
title_en: Cloud of Jellyfish
section: features/passive
source_url: https://bg3.wiki/wiki/Cloud_of_Jellyfish
source_revision: 432179
source_lastmod: '2026-11-28T13:27:04Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passives that gain benefits at higher levels
- Class features
- Passive features
- Patch 8 content
uids:
- Swarmkeeper_Jellyfish
- Interrupt_GatheredSwarm_Jellyfish_Attack
- Interrupt_GatheredSwarm_Jellyfish_Shock
- Interrupt_GatheredSwarm_Jellyfish_Teleport
properties:
  _: 'Recharge: Per turn'
---

# Cloud of Jellyfish

**Cloud of Jellyfish** is passive feature available to [Swarmkeepers](https://bg3.wiki/wiki/Swarmkeeper). It turns the Gathered Swarm into jellyfish that deal [Lightning](https://bg3.wiki/wiki/Lightning) damage and can shock enemies. This feature can be switched out at level up.

## Description

You gain a swarm of jellyfish that fights on your side. Once per round, the swarm can assist you in one of three ways after you attack an enemy: it can attack and deal additional [Lightning](https://bg3.wiki/wiki/Lightning) damage, [Shock](https://bg3.wiki/wiki/Shocked) your enemy, or teleport you to a safer location.

## Properties

- **Details**

- Recharge: Per turn

## At higher levels

At level 11, [Mighty Swarm](https://bg3.wiki/wiki/Mighty_Swarm) upgrades the Cloud of Jellyfish option to [Mighty Cloud of Jellyfish](https://bg3.wiki/wiki/Mighty_Cloud_of_Jellyfish).

## Technical details

UID

`Swarmkeeper_Jellyfish`

Property flags: Highlighted

Boost context: `OnCreate`

Stats functor context: `OnCreate`

## Reaction: Cloud of Jellyfish: Attack

[Cloud of Jellyfish: Attack](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Attack)

Use your swarm to attack the same target and deal 1d6 [Lightning](https://bg3.wiki/wiki/Lightning) damage.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Jellyfish_Attack`

## Reaction: Cloud of Jellyfish: Shocking Sting

[Cloud of Jellyfish: Shocking Sting](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Shocking_Sting)

Use your swarm [Shock](https://bg3.wiki/wiki/Shocked_(Condition)) your target.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Jellyfish_Shock`

## Reaction: Cloud of Jellyfish: Teleport

[Cloud of Jellyfish: Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Teleport)

Use your swarm to [Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Teleport_(class_action)) you to a new location.

- Ask
- UID `Interrupt_GatheredSwarm_Jellyfish_Teleport`

## How to learn

Classes:

- Class level 3: [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper)

## Notes

- The different swarm options all share a cooldown. Only one of them can be used in a single round.
