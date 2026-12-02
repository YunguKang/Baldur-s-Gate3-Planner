---
id: legion-of-bees-knockback
title_en: 'Legion of Bees: Knockback'
section: features/actions
source_url: https://bg3.wiki/wiki/Legion_of_Bees:_Knockback
source_revision: 415448
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Bee_Knockback
- SwarmKeeper
---

# Legion of Bees: Knockback

**Legion of Bees: Knockback** is a free reaction available to [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper) rangers who have chosen the [Legion of Bees](https://bg3.wiki/wiki/Legion_of_Bees). It can be triggered once per turn when hitting an enemy to potentially push it away.

## Description

Use your swarm to push your target back 5 m (17 ft)

## At higher levels

At level 11, [Mighty Swarm](https://bg3.wiki/wiki/Mighty_Swarm) upgrades this ability to [Legion of Bees: Mighty Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Knockback) with an additional [Prone](https://bg3.wiki/wiki/Prone) effect.

## Technical details

UID

`Interrupt_GatheredSwarm_Bee_Knockback`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## How to learn

Granted by features:

- [Legion of Bees](https://bg3.wiki/wiki/Legion_of_Bees)

## Bugs

- This action is missing the hit VFX found in [Legion of Bees: Mighty Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Knockback).
- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) when a target successfully rolls a saving throw against this reaction.
