---
id: cloud-of-jellyfish-shocking-sting
title_en: 'Cloud of Jellyfish: Shocking Sting'
section: features/actions
source_url: https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Shocking_Sting
source_revision: 448431
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_GatheredSwarm_Jellyfish_Shock
- SwarmKeeper
---

# Cloud of Jellyfish: Shocking Sting

**Cloud of Jellyfish: Shocking Sting** is a free reaction available to [Swarmkeeper](../../classes/subclasses/swarmkeeper.md) rangers who have chosen the [Cloud of Jellyfish](../passive/cloud-of-jellyfish.md). It can be triggered once per turn when hitting an enemy to potentially shock it.

## Description

Use your swarm [Shock](../../conditions/shocked.md) your target.

## At higher levels

At level 11, [Mighty Swarm](../passive/mighty-swarm.md) upgrades this ability to [Cloud of Jellyfish: Mighty Shocking Sting](cloud-of-jellyfish-mighty-shocking-sting.md) which additionally [Disarms](../../conditions/disarmed.md) the target.

## Technical details

UID

`Interrupt_GatheredSwarm_Jellyfish_Shock`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## Condition: Shocked

**[Shocked](../../conditions/shocked.md)**

Duration: 1 turn

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([Spell save DC](../../core-rules/dice-rolls.md))

- Cannot take [Reactions](../../core-rules/resources.md) and has [Disadvantage](../../core-rules/advantage.md) on [Ability Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md) using [Dexterity](../../core-rules/abilities/dexterity.md).

## How to learn

Granted by features:

- [Cloud of Jellyfish](../passive/cloud-of-jellyfish.md)

## Bugs

- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](../../equipment/footwear/boots-of-stormy-clamour.md), [Coldbrim Hat](../../equipment/headwear/coldbrim-hat.md), and [Diadem of Arcane Synergy](../../equipment/headwear/diadem-of-arcane-synergy.md) when a target successfully rolls a saving throw against this reaction.
