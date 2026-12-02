---
id: flurry-of-moths-mighty-blinding-swarm
title_en: 'Flurry of Moths: Mighty Blinding Swarm'
section: features/actions
source_url: https://bg3.wiki/wiki/Flurry_of_Moths:_Mighty_Blinding_Swarm
source_revision: 415440
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Moth_Slow
- SwarmKeeper
---

# Flurry of Moths: Mighty Blinding Swarm

**Flurry of Moths: Mighty Blinding Swarm** is a free reaction available to [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper) rangers who have chosen the [Flurry of Moths](https://bg3.wiki/wiki/Flurry_of_Moths). It can be triggered once per turn when hitting an enemy to potentially blind it. It is the upgraded version of [Flurry of Moths: Blinding Swarm](https://bg3.wiki/wiki/Flurry_of_Moths:_Blinding_Swarm) unlocked at level 11 with [Mighty Swarm](https://bg3.wiki/wiki/Mighty_Swarm).

## Description

Use your swarm to [Blind](https://bg3.wiki/wiki/Blinded) and [Slow](https://bg3.wiki/wiki/Slowed) your target.

## Technical details

UID

`Interrupt_GatheredSwarm_Moth_Slow`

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

## Condition: Slowed

**[Slowed](https://bg3.wiki/wiki/Slowed)**

Duration: 1 turn

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity's [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) is halved, and its [Armour Class](https://bg3.wiki/wiki/Armour_Class) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) are reduced by 2.
- The entity can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction)*[[See Notes](https://bg3.wiki/wiki/Slowed#Notes)]* or make more than 1 attack per turn,*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]* and can only take either an [Action](https://bg3.wiki/wiki/Resources#Action) or a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](https://bg3.wiki/wiki/Slowed#Bugs)]*

## How to learn

Granted by features:

- [Mighty Flurry of Moths](https://bg3.wiki/wiki/Mighty_Flurry_of_Moths)

## Notes

- The [Blinded](https://bg3.wiki/wiki/Blinded) condition only lasts 1 turn and ends at the start of the enemy's turn. This means it will not affect the enemy for even a single turn.

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) when a target successfully rolls a saving throw against this reaction.
