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

**Legion of Bees: Mighty Knockback** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Legion of Bees](../passive/legion-of-bees.md). It can be triggered once per turn when hitting an enemy to potentially push it away and knock it prone. It is the upgraded version of [Legion of Bees: Knockback](legion-of-bees-knockback.md) unlocked at level 11.

## Description

Use your swarm to push your target back 5 m (17 ft) and knock them [Prone](../../conditions/prone.md).

## Technical details

UID

`Interrupt_GatheredSwarm_Bee_Prone`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## Condition: Prone

**[Prone](../../conditions/prone.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Can't move or take [Actions](../../core-rules/resources.md), [Bonus Actions](../../core-rules/resources.md), or [Reactions](../../core-rules/resources.md), and has [Disadvantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md).
- Attacks against a Prone creature have [Advantage](../../core-rules/advantage.md) if they're made within 3 m (10 ft) of the creature.
- A Prone creature must spend half its [Movement Speed](../../core-rules/resources.md) to stand up.
- Falling Prone immediately ends [Concentration](../../core-rules/concentration.md).
- If a creatures falls Prone on its turn, the turn immediately ends.

## How to learn

Granted by features:

- [Mighty Legion of Bees](../passive/mighty-legion-of-bees.md)

## Bugs

- This action does not knockback the target, as it lacks the `Force(5)` function found in [Legion of Bees: Knockback](legion-of-bees-knockback.md).
- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md) when a target successfully rolls a saving throw against this reaction.
