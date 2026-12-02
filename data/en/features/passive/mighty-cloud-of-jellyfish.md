---
id: mighty-cloud-of-jellyfish
title_en: Mighty Cloud of Jellyfish
section: features/passive
source_url: https://bg3.wiki/wiki/Mighty_Cloud_of_Jellyfish
source_revision: 420959
source_lastmod: '2026-11-28T13:27:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class features
- Passive features
- Patch 8 content
uids:
- Swarmkeeper_Jellyfish_Mighty
- Interrupt_GatheredSwarm_Jellyfish_Attack
- Interrupt_GatheredSwarm_Jellyfish_Disarmed
- Interrupt_GatheredSwarm_Jellyfish_BoostedTeleport
properties:
  _: 'Recharge: Per turn'
---

# Mighty Cloud of Jellyfish

**Mighty Cloud of Jellyfish** is passive feature available to [Swarmkeepers](../../classes/subclasses/swarmkeeper.md). It turns the Gathered Swarm into jellyfish that deal [Lightning](../../core-rules/damage-types/lightning.md) damage and can shock enemies. This feature can be switched out at level up.

## Description

You gain a mighty swarm of jellyfish that fights on your side. Once per round, the swarm can assist you in one of three ways after you attack an enemy: it can attack and deal additional [Lightning](../../core-rules/damage-types/lightning.md) damage, [Shock](../../conditions/shocked.md) your enemy, or teleport you to a safer location.

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`Swarmkeeper_Jellyfish_Mighty`

## Reaction: Cloud of Jellyfish: Attack

[Cloud of Jellyfish: Attack](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Attack)

Use your swarm to attack the same target and deal 1d6 [Lightning](../../core-rules/damage-types/lightning.md) damage.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Jellyfish_Attack`

## Reaction: Cloud of Jellyfish: Mighty Shocking Sting

[Cloud of Jellyfish: Mighty Shocking Sting](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Shocking_Sting)

Use your swarm to [Shock](../../conditions/shocked.md) and [Disarm](../../conditions/disarmed.md) your target.

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Jellyfish_Disarmed`

## Reaction: Cloud of Jellyfish: Mighty Teleport

[Cloud of Jellyfish: Mighty Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Teleport)

Use your swarm to [Teleport](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Teleport_(class_action)) to a new location within 5 m (17 ft) and gain a temporary +2 bonus to your [Armour Class](../../core-rules/armour-class.md).

- Recharge: Per turn
- Ask
- UID `Interrupt_GatheredSwarm_Jellyfish_BoostedTeleport`

## How to learn

Classes:

- Class level 11: [Swarmkeeper](../../classes/subclasses/swarmkeeper.md)

## Notes

- The different swarm options all share a cooldown. Only one of them can be used in a single round.
