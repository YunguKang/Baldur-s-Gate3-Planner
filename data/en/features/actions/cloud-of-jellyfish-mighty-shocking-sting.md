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

**Cloud of Jellyfish: Mighty Shocking Sting** is a free reaction available to [Swarmkeeper](https://bg3.wiki/wiki/Swarmkeeper) rangers who have chosen the [Cloud of Jellyfish](https://bg3.wiki/wiki/Cloud_of_Jellyfish). It can be triggered once per turn when hitting an enemy to potentially shock and disarm it. It is the upgraded version of [Cloud of Jellyfish: Shocking Sting](https://bg3.wiki/wiki/Cloud_of_Jellyfish:_Shocking_Sting) unlocked at level 11 with [Mighty Swarm](https://bg3.wiki/wiki/Mighty_Swarm).

## Description

Use your swarm to [Shock](https://bg3.wiki/wiki/Shocked) and [Disarm](https://bg3.wiki/wiki/Disarmed) your target.

## Technical details

UID

`Interrupt_GatheredSwarm_Jellyfish_Disarmed`

Interrupt Contexts

`OnCastHit`

Stack

`SwarmKeeper`

## Condition: Shocked

**[Shocked](https://bg3.wiki/wiki/Shocked)**

Duration: 1 turn

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Cannot take [Reactions](https://bg3.wiki/wiki/Resources#Reaction) and has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Ability Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throws) using [Dexterity](https://bg3.wiki/wiki/Dexterity).

## Condition: Disarmed

**[Disarmed](https://bg3.wiki/wiki/Disarmed)**

Duration: 1 turn

[STR](https://bg3.wiki/wiki/Strength) [Save](https://bg3.wiki/wiki/Saving_throws) ([Spell save DC](https://bg3.wiki/wiki/Dice_rolls#Spell_save_DC))

- Affected entity has dropped its weapon to the ground.

## How to learn

Granted by features:

- [Mighty Cloud of Jellyfish](https://bg3.wiki/wiki/Mighty_Cloud_of_Jellyfish)

## Bugs

- This action cannot actually disarm a target because it applies [Disarmed](https://bg3.wiki/wiki/Disarmed) instead of [Weapon Dropped!](https://bg3.wiki/wiki/Weapon_Dropped!), the former of which is used as a tooltip description markup for spells which apply disarm conditions such as the latter.
- A hidden technical condition, which is responsible for applying a visual effect to targets, triggers the passives from [Boots of Stormy Clamour](https://bg3.wiki/wiki/Boots_of_Stormy_Clamour), [Coldbrim Hat](https://bg3.wiki/wiki/Coldbrim_Hat), and [Diadem of Arcane Synergy](https://bg3.wiki/wiki/Diadem_of_Arcane_Synergy) when a target successfully rolls a saving throw against this reaction.
