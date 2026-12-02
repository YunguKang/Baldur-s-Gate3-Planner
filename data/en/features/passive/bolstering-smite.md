---
id: bolstering-smite
title_en: Bolstering Smite
section: features/passive
source_url: https://bg3.wiki/wiki/Bolstering_Smite
source_revision: 432129
source_lastmod: '2026-11-28T13:24:39Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Paladin_SmiteSpellsSupport_Helmet_Passive
---

# Bolstering Smite

**Bolstering Smite** is a passive feature that gives the wearer temporary hit points when they inflict a condition with a smite.

## Description

When you apply a condition with one of your Smite spells, you gain [Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to your [Charisma modifier](https://bg3.wiki/wiki/Charisma).

Can only have temporary hit points from one source.

## Technical details

UID

`MAG_Paladin_SmiteSpellsSupport_Helmet_Passive`

Stats functor context: `OnStatusApply`

## Condition: Temporary Hit Points (Bolstering Smite)

**[Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points_(Bolstering_Smite))**

- Gained Charisma modifier [temporary hit points](https://bg3.wiki/wiki/Temporary_Hit_Points) from Bolstering Smite.

## How to learn

Granted by the equipment:

- [Helmet of Smiting](https://bg3.wiki/wiki/Helmet_of_Smiting)

## Notes

- The spells that currently work with Bolstering Smite are: [Banishing Smite](https://bg3.wiki/wiki/Banishing_Smite), [Blinding Smite](https://bg3.wiki/wiki/Blinding_Smite), [Branding Smite](https://bg3.wiki/wiki/Branding_Smite), [Searing Smite](https://bg3.wiki/wiki/Searing_Smite), and [Wrathful Smite](https://bg3.wiki/wiki/Wrathful_Smite).

## Bugs

- Bolstering Smite does not function with [Thunderous Smite](https://bg3.wiki/wiki/Thunderous_Smite) or [Staggering Smite](https://bg3.wiki/wiki/Staggering_Smite).
- Any application of [Frightened](https://bg3.wiki/wiki/Frightened) by the wearer triggers Bolstering Smite.
- Though not stated in the description, the temporary hit points only last for two turns.
  - The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points which have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
