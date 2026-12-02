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

> See also: [Cosmic Omen of Weal: Saving Throw](https://bg3.wiki/wiki/Cosmic_Omen_of_Weal:_Saving_Throw)

**Cosmic Omen of Woe: Saving Throw** is a reaction granted to [Circle of the Stars](https://bg3.wiki/wiki/Circle_of_the_Stars) druids that allows them to make enemies fail their saving throws.

## Description

Subtract 1d6 from a [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Properties

- **Cost**: [Reaction](https://bg3.wiki/wiki/Resources#Reaction) + [Cosmic Omen](https://bg3.wiki/wiki/Cosmic_Omen_(resource))

## Technical details

UID

`Interrupt_CosmicOmen_Woe_SavingThrow`

Interrupt Contexts

`OnPostRoll`

Stack

`CosmicOmen`

## How to learn

Granted by conditions:

- [Cosmic Omen of Woe](https://bg3.wiki/wiki/Cosmic_Omen_of_Woe)

## Notes

- Granted by using [Cosmic Omen](https://bg3.wiki/wiki/Cosmic_Omen) during a [Long Rest](https://bg3.wiki/wiki/Long_Rest).

## Bugs

- Due to a bug in reaction processing, if Cosmic Omen of Weal: Saving Throw forces an enemy to fail a saving throw, a few abilities with multiple requirements have those requirements ignored. This is known to happen with [Piercing Shot](https://bg3.wiki/wiki/Piercing_Shot), [Profane Scourge](https://bg3.wiki/wiki/Profane_Scourge), and [Slay](https://bg3.wiki/wiki/Slay).
