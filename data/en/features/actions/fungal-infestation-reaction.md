---
id: fungal-infestation-reaction
title_en: Fungal Infestation (reaction)
section: features/actions
source_url: https://bg3.wiki/wiki/Fungal_Infestation_(reaction)
source_revision: 418748
source_lastmod: '2026-11-24T05:43:18Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_FungalInfestation
properties:
  Cost: Reaction + Fungal Infestation Charge
---

# Fungal Infestation (reaction)

> This article is about the reaction that triggers on a kill. For the class action that lets the player manually raise a Fungal Zombie, see [Fungal Infestation](fungal-infestation.md).

**Fungal Infestation** is a reaction gained by [Circle of the Spores](../../classes/subclasses/circle-of-the-spores.md) druids at level 6 that allows them to raise a [Fungal Zombie](../../creatures/fungal-zombie.md) from a nearby beast or humanoid that has been killed. It is a reaction version of the class action [Fungal Infestation](fungal-infestation.md).

## Description

When an enemy dies, turn their corpse into a mildewed, mould-encrusted zombie.

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md) + [Fungal Infestation Charge](../other/fungal-infestation-charge.md)

## Technical details

UID

`Interrupt_FungalInfestation`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnStatusApplied`, `OnStatusRemoved`

## Creature: Fungal Zombie

| [STR](../../core-rules/abilities/strength.md) **16** (+3) | [DEX](../../core-rules/abilities/dexterity.md) **6** (-2) | [CON](../../core-rules/abilities/constitution.md) **16** (+3) | [INT](../../core-rules/abilities/intelligence.md) **3** (-4) | [WIS](../../core-rules/abilities/wisdom.md) **6** (-2) | [CHA](../../core-rules/abilities/charisma.md) **5** (-3) |
|---|---|---|---|---|---|
| Duration | Duration | Duration | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) | Until [long rest](../../core-rules/resting.md) |
| Hit Points | Hit Points | Hit Points | 9 | 9 | 9 |
| Armour Class | Armour Class | Armour Class | 8 | 8 | 8 |

- **[Slam](slam-animate-dead-zombie.md) (Action)**: Hit a target with your bare fists and infect it with the [Crawling Gnaw](https://bg3.wiki/wiki/Crawling_Gnaw_(Condition)).

## How to learn

Other ways to learn:

- Granted when learning [Fungal Infestation](fungal-infestation.md).
