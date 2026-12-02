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

**Legion of Bees: Attack** is a free reaction available to [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper) rangers who have chosen the [Legion of Bees](https://bg3.wiki/wiki/Legion_of_Bees). It can be triggered once per turn when hitting an enemy to deal additional damage.

## Description

Use your swarm to attack the same target and deal 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) damage.

## Properties

Damage: 1~61d6 [Piercing](https://bg3.wiki/wiki/Piercing)

## At higher levels

At level 11, [Mighty Swarm](https://bg3.wiki/wiki/Mighty_Swarm) increases the damage to 1d8 [Piercing](https://bg3.wiki/wiki/Piercing).

## Technical details

UID

`Interrupt_GatheredSwarm_Bee_Attack`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## How to learn

Granted by features:

- [Legion of Bees](https://bg3.wiki/wiki/Legion_of_Bees)
- [Mighty Legion of Bees](https://bg3.wiki/wiki/Mighty_Legion_of_Bees)

## Notes

- Due to [Prey's Scent](https://bg3.wiki/wiki/Prey%27s_Scent_(Swarmkeeper)), this ability will deal an additional 1d6 [Piercing](https://bg3.wiki/wiki/Piercing) to targets marked with [Hunter's Mark](https://bg3.wiki/wiki/Hunter%27s_Mark). This damage does not increase with [Mighty Swarm](https://bg3.wiki/wiki/Mighty_Swarm).
- The damage from both this ability and the Prey's Scent bonus damage is considered non-magical for the purposes of [resistances](https://bg3.wiki/wiki/Resistance).

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to struck targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy).
