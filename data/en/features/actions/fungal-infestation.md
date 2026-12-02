---
id: fungal-infestation
title_en: Fungal Infestation
section: features/actions
source_url: https://bg3.wiki/wiki/Fungal_Infestation
source_revision: 415263
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Reactions
- Bugs
- Summoning actions
uids:
- Target_FungalInfestation
properties:
  Cost: Reaction + Fungal Infestation Charge
  Details: 'Range: 3 m (10 ft)'
---

# Fungal Infestation

> This article is about the action learned by Circle of the Spores druids. For the similar action used by Spaw, see [Animating Spores](https://bg3.wiki/wiki/Animating_Spores). For the reaction that triggers automatically, see [Fungal Infestation (reaction)](https://bg3.wiki/wiki/Fungal_Infestation_(reaction)).

**Fungal Infestation** is a action gained by [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) druids at level 6 that allows them to raise a [Fungal Zombie](https://bg3.wiki/wiki/Fungal_Zombie) from a nearby corpse using a resource exclusive to this action.

## Description

Raises a mildewed, mould-encrusted zombie from a corpse.

Target must be a beast or humanoid corpse.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md) + [Fungal Infestation Charge](../other/fungal-infestation-charge.md)
- **Details**: Range: 3 m (10 ft)

## Technical details

UID

`Target_FungalInfestation`

Spell flags

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag))

## Creature: Fungal Zombie

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **6** (-2) | [CON](../../core-rules/abilities/constitution.md) **16** (+3) | [INT](../../core-rules/abilities/intelligence.md) **3** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **6** (-2) | [CHA](../../core-rules/abilities/charisma.md) **5** (-3) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 9 | 9 | 9 |
| Armour Class | Armour Class | Armour Class | 8 | 8 | 8 |

- **[Slam](https://bg3.wiki/wiki/Slam_(Animate_Dead_Zombie)) (Action)**: Hit a target with your bare fists and infect it with the [Crawling Gnaw](https://bg3.wiki/wiki/Crawling_Gnaw_(Condition)).

## How to learn

Classes:

- Class level 6: [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md)

## Notes

- [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) druids get 4 [Fungal Infestation Charges](../other/fungal-infestation-charge.md) at class level 6. These recharge on a long rest.
- As of Patch 8, corpses can be reused for Fungal Infestation.

## Bugs

- Fungal Infestation can create infinite zombies at the end of [Act Two](../../quests/acts/act-two.md) using the recovery station before the boss fight to regain charges paired with being able to raise an [Intellect Devourer](../../creatures/intellect-devourer.md) even after their corpse has been used.
