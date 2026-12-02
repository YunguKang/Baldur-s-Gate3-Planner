---
id: helmet-of-smiting
title_en: Helmet of Smiting
section: equipment/headwear
source_url: https://bg3.wiki/wiki/Helmet_of_Smiting
source_revision: 419475
source_lastmod: '2026-11-25T16:26:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Helmets
- Uncommon items
- Paladin set
- Self-Heal set
uids:
- MAG_Paladin_SmiteSpellsSupport_Helmet
- 0ae1e62c-b36a-4dbc-97fb-e0658b454974
- MAG_Paladin_SmiteSpellsSupport_Helmet
properties:
  _: Consumable by Gale
---

# Helmet of Smiting

The Helmet of Smiting is an uncommon [Helmet](https://bg3.wiki/wiki/Headwear) which grants the wearer [Temporary Hit Points](https://bg3.wiki/wiki/Hit_Points) whenever they apply a [Condition](https://bg3.wiki/wiki/Condition) using a Smite spell.

A set of runes have been expertly worked into the helmet's filigree. Almost imperceptibly - but powerful nonetheless.

## Properties

- [Helmets](https://bg3.wiki/wiki/Helmets)
- Required Proficiency: [Medium Armour](https://bg3.wiki/wiki/Medium_Armour)
- Rarity: Uncommon

- [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)

- Weight: 1 kg (2 lb)
- Price: 115 gp
- UID `MAG_Paladin_SmiteSpellsSupport_Helmet` UUID `0ae1e62c-b36a-4dbc-97fb-e0658b454974` Stats `MAG_Paladin_SmiteSpellsSupport_Helmet`

### Special

The wearer of this item gains:

- [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw) +1

- **[Bolstering Smite](https://bg3.wiki/wiki/Bolstering_Smite)**: When you apply a condition with one of your Smite spells, you gain [Temporary Hit Points](https://bg3.wiki/wiki/Temporary_Hit_Points) equal to your [Charisma modifier](https://bg3.wiki/wiki/Charisma).

## Where to find

- [Selûnite Outpost](https://bg3.wiki/wiki/Sel%C3%BBnite_Outpost) X: 163 Y: -248: Inside a locked gilded chest south-west of the waypoint

## Notes

*Notes included from [Bolstering Smite](https://bg3.wiki/wiki/Bolstering_Smite):*

- The spells that currently work with Bolstering Smite are: [Banishing Smite](https://bg3.wiki/wiki/Banishing_Smite), [Blinding Smite](https://bg3.wiki/wiki/Blinding_Smite), [Branding Smite](https://bg3.wiki/wiki/Branding_Smite), [Searing Smite](https://bg3.wiki/wiki/Searing_Smite), and [Wrathful Smite](https://bg3.wiki/wiki/Wrathful_Smite).

## Bugs

*Bugs included from [Bolstering Smite](https://bg3.wiki/wiki/Bolstering_Smite):*

- Bolstering Smite does not function with [Thunderous Smite](https://bg3.wiki/wiki/Thunderous_Smite) or [Staggering Smite](https://bg3.wiki/wiki/Staggering_Smite).
- Any application of [Frightened](https://bg3.wiki/wiki/Frightened_(condition)) by the wearer triggers Bolstering Smite.
- Though not stated in the description, the temporary hit points only last for two turns.
  - The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points which have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
