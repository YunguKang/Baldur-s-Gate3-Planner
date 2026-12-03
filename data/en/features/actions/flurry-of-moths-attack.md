---
id: flurry-of-moths-attack
title_en: 'Flurry of Moths: Attack'
section: features/actions
source_url: https://bg3.wiki/wiki/Flurry_of_Moths:_Attack
source_revision: 448862
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Moth_Attack
- SwarmKeeper
---

# Flurry of Moths: Attack

**Flurry of Moths: Attack** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Flurry of Moths](../passive/flurry-of-moths.md). It can be triggered once per turn when hitting an enemy to deal additional damage.

## Description

Use your swarm to attack the same target and deal 1d6 [Psychic](../../core-rules/damage-types/psychic.md) damage.

## Properties

Damage: 1~61d6 [Psychic](../../core-rules/damage-types/psychic.md)

## At higher levels

At level 11, [Mighty Swarm](../passive/mighty-swarm.md) increases the damage to 1d8 [Psychic](../../core-rules/damage-types/psychic.md).

## Technical details

UID

`Interrupt_GatheredSwarm_Moth_Attack`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## How to learn

Granted by features:

- [Flurry of Moths](../passive/flurry-of-moths.md)
- [Mighty Flurry of Moths](../passive/mighty-flurry-of-moths.md)

## Notes

- Due to [Prey's Scent](../passive/preys-scent-swarmkeeper.md), this ability will deal an additional 1d6 [Psychic](../../core-rules/damage-types/psychic.md) to targets marked with [Hunter's Mark](../../spells/level-1/hunters-mark.md). This damage does not increase with [Mighty Swarm](../passive/mighty-swarm.md).

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md).
