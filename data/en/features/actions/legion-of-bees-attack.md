---
id: legion-of-bees-attack
title_en: 'Legion of Bees: Attack'
section: features/actions
source_url: https://bg3.wiki/wiki/Legion_of_Bees:_Attack
source_revision: 449031
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Bee_Attack
- SwarmKeeper
---

# Legion of Bees: Attack

**Legion of Bees: Attack** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Legion of Bees](../passive/legion-of-bees.md). It can be triggered once per turn when hitting an enemy to deal additional damage.

## Description

Use your swarm to attack the same target and deal 1d6 [Piercing](../../core-rules/damage-types/piercing.md) damage.

## Properties

Damage: 1~61d6 [Piercing](../../core-rules/damage-types/piercing.md)

## At higher levels

At level 11, [Mighty Swarm](../passive/mighty-swarm.md) increases the damage to 1d8 [Piercing](../../core-rules/damage-types/piercing.md).

## Technical details

UID

`Interrupt_GatheredSwarm_Bee_Attack`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## How to learn

Granted by features:

- [Legion of Bees](../passive/legion-of-bees.md)
- [Mighty Legion of Bees](../passive/mighty-legion-of-bees.md)

## Notes

- Due to [Prey's Scent](../passive/preys-scent-swarmkeeper.md), this ability will deal an additional 1d6 [Piercing](../../core-rules/damage-types/piercing.md) to targets marked with [Hunter's Mark](../../spells/level-1/hunters-mark.md). This damage does not increase with [Mighty Swarm](../passive/mighty-swarm.md).
- The damage from both this ability and the Prey's Scent bonus damage is considered non-magical for the purposes of [resistances](../../core-rules/resistances.md).

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).
