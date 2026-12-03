---
id: cloud-of-jellyfish-attack
title_en: 'Cloud of Jellyfish: Attack'
section: features/actions
source_url: https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Attack
source_revision: 448905
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Jellyfish_Attack
- SwarmKeeper
---

# Cloud of Jellyfish: Attack

**Cloud of Jellyfish: Attack** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Cloud of Jellyfish](../passive/cloud-of-jellyfish.md). It can be triggered once per turn when hitting an enemy to deal additional damage.

## Description

Use your swarm to attack the same target and deal 1d6 [Lightning](../../core-rules/damage-types/lightning.md) damage.

## Properties

Damage: 1~61d6 [Lightning](../../core-rules/damage-types/lightning.md)

## At higher levels

At level 11, [Mighty Swarm](../passive/mighty-swarm.md) increases the damage to 1d8 [Lightning](../../core-rules/damage-types/lightning.md).

## Technical details

UID

`Interrupt_GatheredSwarm_Jellyfish_Attack`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## How to learn

Granted by features:

- [Cloud of Jellyfish](../passive/cloud-of-jellyfish.md)
- [Mighty Cloud of Jellyfish](../passive/mighty-cloud-of-jellyfish.md)

## Notes

- Due to [Prey's Scent](../passive/preys-scent-swarmkeeper.md), this ability will deal an additional 1d6 [Lightning](../../core-rules/damage-types/lightning.md) to targets marked with [Hunter's Mark](../../spells/level-1/hunters-mark.md). This damage does not increase with [Mighty Swarm](../passive/mighty-swarm.md).

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).
