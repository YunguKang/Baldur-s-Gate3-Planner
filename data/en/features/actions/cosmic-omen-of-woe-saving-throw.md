---
id: cosmic-omen-of-woe-saving-throw
title_en: 'Cosmic Omen of Woe: Saving Throw'
section: features/actions
source_url: https://bg3.wiki/wiki/Cosmic_Omen_of_Woe:_Saving_Throw
source_revision: 448550
source_lastmod: '2026-11-24T05:43:04Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_CosmicOmen_Woe_SavingThrow
- CosmicOmen
properties:
  Cost: Reaction + Cosmic Omen
---

# Cosmic Omen of Woe: Saving Throw

> See also: [Cosmic Omen of Weal: Saving Throw](cosmic-omen-of-weal-saving-throw.md)

**Cosmic Omen of Woe: Saving Throw** is a reaction granted to [Circle of the Stars](../../classes/subclasses/circle-of-the-stars.md) druids that allows them to make enemies fail their saving throws.

## Description

Subtract 1d6 from a [Saving Throw](../../core-rules/saving-throws.md).

## Properties

- **Cost**: [Reaction](../../core-rules/resources.md) + [Cosmic Omen](../other/cosmic-omen-resource.md)

## Technical details

UID

`Interrupt_CosmicOmen_Woe_SavingThrow`

Interrupt Contexts

`OnPostRoll`

Stack

`CosmicOmen`

## How to learn

Granted by conditions:

- [Cosmic Omen of Woe](../../conditions/cosmic-omen-of-woe.md)

## Notes

- Granted by using [Cosmic Omen](../passive/cosmic-omen.md) during a [Long Rest](../../core-rules/resting.md).

## Bugs

- Due to a bug in reaction processing, if Cosmic Omen of Weal: Saving Throw forces an enemy to fail a saving throw, a few abilities with multiple requirements have those requirements ignored. This is known to happen with [Piercing Shot](piercing-shot.md), [Profane Scourge](profane-scourge.md), and [Slay](slay.md).
