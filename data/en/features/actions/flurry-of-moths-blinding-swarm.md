---
id: flurry-of-moths-blinding-swarm
title_en: 'Flurry of Moths: Blinding Swarm'
section: features/actions
source_url: https://bg3.wiki/wiki/Flurry_of_Moths:_Blinding_Swarm
source_revision: 448517
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Moth_Blind
- SwarmKeeper
---

# Flurry of Moths: Blinding Swarm

**Flurry of Moths: Blinding Swarm** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Flurry of Moths](../passive/flurry-of-moths.md). It can be triggered once per turn when hitting an enemy to potentially blind it.

## Description

Use your swarm to [Blind](../../conditions/blinded.md) your target.

## At higher levels

At level 11, [Mighty Swarm](../passive/mighty-swarm.md) upgrades this ability to [Flurry of Moths: Mighty Blinding Swarm](flurry-of-moths-mighty-blinding-swarm.md) with an additional [Slow](../../conditions/slowed.md) effect.

## Technical details

UID

`Interrupt_GatheredSwarm_Moth_Blind`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## Condition: Blinded

**[Blinded](../../conditions/blinded.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Has [Disadvantage](../../core-rules/advantage.md) on [Attack Rolls](../../core-rules/attacks.md). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](../../core-rules/advantage.md).

## How to learn

Granted by features:

- [Flurry of Moths](../passive/flurry-of-moths.md)

## Notes

- The [Blinded](../../conditions/blinded.md) condition only lasts 1 turn and ends at the start of the enemy's turn. This means it will not affect the enemy for even a single turn.

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md) when a target successfully rolls a saving throw against this reaction.
