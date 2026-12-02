---
id: natures-vengeance
title_en: Nature's Vengeance
section: features/passive
source_url: https://bg3.wiki/wiki/Nature's_Vengeance
source_revision: 432913
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- UNI_MartyrAmulet_Passive
---

# Nature's Vengeance

**Nature's Vengeance** is a passive feature which inflicts extra conditions based on the type of surface the wearer is standing on.

## Description

When the wearer stands on certain surfaces and casts a spell that deals damage, the target also suffers the surface's effects.

Qualifying surfaces are [Fire](https://bg3.wiki/wiki/Fire_(surface)), [Acid](https://bg3.wiki/wiki/Acid_(surface)), [Caustic Brine](https://bg3.wiki/wiki/Caustic_Brine), and [Simple Toxin](https://bg3.wiki/wiki/Simple_Toxin_(surface)).

## Technical details

UID

`UNI_MartyrAmulet_Passive`

Stats functor context: `OnDamage`

## Condition: Burning

**[Burning](https://bg3.wiki/wiki/Burning)**

Duration: 2 turns

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## Condition: Caustic Brine

**[Caustic Brine](https://bg3.wiki/wiki/Caustic_Brine_(condition))**

Duration: 2 turns

- Takes 1d4 [Acid](https://bg3.wiki/wiki/Acid) damage per turn.

## Condition: Poisoned

**[Poisoned](https://bg3.wiki/wiki/Poisoned)**

Duration: 2 turns

- Suffers [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Ability Checks](https://bg3.wiki/wiki/Checks).

## Condition: Acid

**[Acid](https://bg3.wiki/wiki/Acid_(condition))**

Duration: 2 turns

- Reduces [Armour Class](https://bg3.wiki/wiki/Armour_Class) by 2.

## How to learn

Granted by the equipment:

- [Amulet of Elemental Torment](https://bg3.wiki/wiki/Amulet_of_Elemental_Torment)

## Notes

- The surface effects applied by Nature's Vengeance are:
  - [Fire](https://bg3.wiki/wiki/Fire_(surface)): Apply [Burning](https://bg3.wiki/wiki/Burning) for 2 turns. Deals the first tick of 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage immediately.
  - [Caustic Brine](https://bg3.wiki/wiki/Caustic_Brine): Apply [Caustic Brine](https://bg3.wiki/wiki/Caustic_Brine_(condition)) for 2 turns. Deals the first tick of 1d4 [Acid](https://bg3.wiki/wiki/Acid) damage immediately.
  - [Simple Toxin](https://bg3.wiki/wiki/Simple_Toxin_(surface)): Apply [Poisoned](https://bg3.wiki/wiki/Poisoned) for 2 turns.
  - [Acid](https://bg3.wiki/wiki/Acid_(surface)): Apply [Acid](https://bg3.wiki/wiki/Acid_(condition)) for 2 turns.
- Nature's Vengeance does not work with any other surfaces. This includes the other basic elemental surfaces like [Ice](https://bg3.wiki/wiki/Ice) surfaces or [Electrified Water](https://bg3.wiki/wiki/Electrified_Water) surfaces.
- Valid poison surfaces can be created by breaking [Simple Toxin](https://bg3.wiki/wiki/Simple_Toxin) vials or with [Chromatic Orb](https://bg3.wiki/wiki/Chromatic_Orb). Surfaces created by breaking stronger poisons like [Serpent Fang Toxin](https://bg3.wiki/wiki/Serpent_Fang_Toxin) are different and do not work.
