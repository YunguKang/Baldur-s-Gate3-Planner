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

The Helmet of Smiting is an uncommon [Helmet](../other/headwear.md) which grants the wearer [Temporary Hit Points](../../core-rules/hit-points.md) whenever they apply a [Condition](../../core-rules/conditions.md) using a Smite spell.

A set of runes have been expertly worked into the helmet's filigree. Almost imperceptibly - but powerful nonetheless.

## Properties

- [Helmets](../other/headwear.md)
- Required Proficiency: [Medium Armour](../armour/armour.md)
- Rarity: Uncommon

- [Consumable](https://bg3.wiki/wiki/List_of_Items_consumable_by_Gale) by [Gale](https://bg3.wiki/wiki/Gale)

- Weight: 1 kg (2 lb)
- Price: 115 gp
- UID `MAG_Paladin_SmiteSpellsSupport_Helmet` UUID `0ae1e62c-b36a-4dbc-97fb-e0658b454974` Stats `MAG_Paladin_SmiteSpellsSupport_Helmet`

### Special

The wearer of this item gains:

- [Constitution](../../core-rules/abilities/constitution.md) [Saving Throws](../../core-rules/saving-throws.md) +1

- **[Bolstering Smite](../../features/passive/bolstering-smite.md)**: When you apply a condition with one of your Smite spells, you gain [Temporary Hit Points](../../core-rules/hit-points.md) equal to your [Charisma modifier](../../core-rules/abilities/charisma.md).

## Where to find

- [Selûnite Outpost](../../locations/selunite-outpost.md) X: 163 Y: -248: Inside a locked gilded chest south-west of the waypoint

## Notes

*Notes included from [Bolstering Smite](../../features/passive/bolstering-smite.md):*

- The spells that currently work with Bolstering Smite are: [Banishing Smite](../../spells/level-5/banishing-smite.md), [Blinding Smite](../../spells/level-3/blinding-smite.md), [Branding Smite](../../spells/level-2/branding-smite.md), [Searing Smite](../../spells/level-1/searing-smite.md), and [Wrathful Smite](../../spells/level-1/wrathful-smite.md).

## Bugs

*Bugs included from [Bolstering Smite](../../features/passive/bolstering-smite.md):*

- Bolstering Smite does not function with [Thunderous Smite](../../spells/level-1/thunderous-smite.md) or [Staggering Smite](../../spells/level-4/staggering-smite.md).
- Any application of [Frightened](../../conditions/frightened.md) by the wearer triggers Bolstering Smite.
- Though not stated in the description, the temporary hit points only last for two turns.
  - The temporary hit points only have a `StackPriority` of 1, and as such are overridden by any other source of temporary hit points which have a `StackPriority` of 1 or higher, even if the new source is of a lesser value.
