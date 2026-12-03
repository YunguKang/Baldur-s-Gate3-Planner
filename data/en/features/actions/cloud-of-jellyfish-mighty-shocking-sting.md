---
id: cloud-of-jellyfish-mighty-shocking-sting
title_en: 'Cloud of Jellyfish: Mighty Shocking Sting'
section: features/actions
source_url: https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Mighty_Shocking_Sting
source_revision: 415370
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Jellyfish_Disarmed
- SwarmKeeper
---

# Cloud of Jellyfish: Mighty Shocking Sting

**Cloud of Jellyfish: Mighty Shocking Sting** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Cloud of Jellyfish](../passive/cloud-of-jellyfish.md). It can be triggered once per turn when hitting an enemy to potentially shock and disarm it. It is the upgraded version of [Cloud of Jellyfish: Shocking Sting](cloud-of-jellyfish-shocking-sting.md) unlocked at level 11 with [Mighty Swarm](../passive/mighty-swarm.md).

## Description

Use your swarm to [Shock](../../conditions/shocked.md) and [Disarm](../../conditions/disarmed.md) your target.

## Technical details

UID

`Interrupt_GatheredSwarm_Jellyfish_Disarmed`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## Condition: Shocked

**[Shocked](../../conditions/shocked.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot take [Reactions](../../core-rules/resources.md) and has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Dexterity](../../core-rules/abilities/dexterity.md).

## Condition: Disarmed

**[Disarmed](../../conditions/disarmed.md)**

Duration: 1 turn

[STR](../../core-rules/abilities/strength.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Affected entity has dropped its weapon to the ground.

## How to learn

Granted by features:

- [Mighty Cloud of Jellyfish](../passive/mighty-cloud-of-jellyfish.md)

## Bugs

- This action cannot actually disarm a target because it applies [Disarmed](../../conditions/disarmed.md) instead of [Weapon Dropped!](../../conditions/weapon-dropped.md), the former of which is used as a tooltip description markup for spells which apply disarm conditions such as the latter.
- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md) when a target successfully rolls a saving throw against this reaction.
