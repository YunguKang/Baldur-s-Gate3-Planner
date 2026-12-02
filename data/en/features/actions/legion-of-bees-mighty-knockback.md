---
id: legion-of-bees-mighty-knockback
title_en: 'Legion of Bees: Mighty Knockback'
section: features/actions
source_url: https://bg3.wiki/wiki/Legion_of_Bees:_Mighty_Knockback
source_revision: 415450
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Bee_Prone
- SwarmKeeper
---

# Legion of Bees: Mighty Knockback

**Legion of Bees: Mighty Knockback** is a free reaction available to [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper) rangers who have chosen the [Legion of Bees](https://bg3.wiki/wiki/Legion_of_Bees). It can be triggered once per turn when hitting an enemy to potentially push it away and knock it prone. It is the upgraded version of [Legion of Bees: Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Knockback) unlocked at level 11.

## Description

Use your swarm to push your target back 5 m (17 ft) and knock them [Prone](https://bg3.wiki/wiki/Prone).

## Technical details

UID

`Interrupt_GatheredSwarm_Bee_Prone`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## Condition: Prone

**[Prone](https://bg3.wiki/wiki/Prone)**

Duration: 1 turn

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Can't move or take [Actions](https://bg3.wiki/wiki/Resources#Action), [Bonus Actions](https://bg3.wiki/wiki/Resources#Bonus_Action), or [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Strength](https://bg3.wiki/wiki/Strength) and [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Attacks against a Prone creature have [Advantage](https://bg3.wiki/wiki/Advantage) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](https://bg3.wiki/wiki/Resources#Movement_speed) to stand up.
- Falling Prone immediately ends [Concentration](https://bg3.wiki/wiki/Concentration).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by features:

- [Mighty Legion of Bees](https://bg3.wiki/wiki/Mighty_Legion_of_Bees)

## Bugs

- This action does not knockback the target, as it lacks the `Force(5)` function found in [Legion of Bees: Knockback](https://bg3.wiki/wiki/Legion_of_Bees:_Knockback).
- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) when a target successfully rolls a saving throw against this reaction.
