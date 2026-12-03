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

**Flurry of Moths: Mighty Blinding Swarm** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Flurry of Moths](../passive/flurry-of-moths.md). It can be triggered once per turn when hitting an enemy to potentially blind it. It is the upgraded version of [Flurry of Moths: Blinding Swarm](flurry-of-moths-blinding-swarm.md) unlocked at level 11 with [Mighty Swarm](../passive/mighty-swarm.md).

## Description

Use your swarm to [Blind](../../conditions/blinded.md) and [Slow](../../conditions/slowed.md) your target.

## Technical details

UID

`Interrupt_GatheredSwarm_Moth_Slow`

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

## Condition: Slowed

**[Slowed](../../conditions/slowed.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity's [Movement Speed](../../core-rules/resources.md) is halved, and its [Armour Class](../../core-rules/armour-class.md) and [Dexterity](../../core-rules/abilities/dexterity.md) [Saving Throws](../../core-rules/saving-throws.md) are reduced by 2.
- The entity can't take [Reactions](../../core-rules/resources.md)*[[See Notes](../../conditions/slowed.md)]* or make more than 1 attack per turn,*[[See: Bugs](../../conditions/slowed.md)]* and can only take either an [Action](../../core-rules/resources.md) or a [Bonus Action](../../core-rules/resources.md).
- Spells cast might be delayed for 1 turn.*[[See: Bugs](../../conditions/slowed.md)]*

## How to learn

Granted by features:

- [Mighty Flurry of Moths](../passive/mighty-flurry-of-moths.md)

## Notes

- The [Blinded](../../conditions/blinded.md) condition only lasts 1 turn and ends at the start of the enemy's turn. This means it will not affect the enemy for even a single turn.

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md) when a target successfully rolls a saving throw against this reaction.
