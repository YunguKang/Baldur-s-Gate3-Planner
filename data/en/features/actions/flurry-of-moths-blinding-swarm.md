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

**Flurry of Moths: Blinding Swarm** is a free reaction available to [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper) rangers who have chosen the [Flurry of Moths](https://bg3.wiki/wiki/Flurry_of_Moths). It can be triggered once per turn when hitting an enemy to potentially blind it.

## Description

Use your swarm to [Blind](https://bg3.wiki/wiki/Blinded) your target.

## At higher levels

At level 11, [Mighty Swarm](https://bg3.wiki/wiki/Mighty_Swarm) upgrades this ability to [Flurry of Moths: Mighty Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Blinding_Swarm) with an additional [Slow](https://bg3.wiki/wiki/Slowed) effect.

## Technical details

UID

`Interrupt_GatheredSwarm_Moth_Blind`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## Condition: Blinded

**[Blinded](https://bg3.wiki/wiki/Blinded)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll). Range of attacks and spells reduced to 3 m (10 ft).
- Attack Rolls against Blinded creatures have [Advantage](https://bg3.wiki/wiki/Advantage).

## How to learn

Granted by features:

- [Flurry of Moths](https://bg3.wiki/wiki/Flurry_of_Moths)

## Notes

- The [Blinded](https://bg3.wiki/wiki/Blinded) condition only lasts 1 turn and ends at the start of the enemy's turn. This means it will not affect the enemy for even a single turn.

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) when a target successfully rolls a saving throw against this reaction.
