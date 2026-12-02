---
id: cinders
title_en: Cinders
section: features/passive
source_url: https://bg3.wiki/wiki/Cinders
source_revision: 432176
source_lastmod: '2026-11-28T13:24:39Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Fire_HeatOnInflictBurning_Boots_Passive
properties:
  _: 'Recharge: Per attack'
---

# Cinders

**Cinders** is a passive feature that allows the wearer to build up heat whenever they burn an enemy.

## Description

Whenever you [Burn](https://bg3.wiki/wiki/Burning) an enemy, you gain 2 turns of [Heat](https://bg3.wiki/wiki/Heat).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_HeatOnInflictBurning_Boots_Passive`

Property flags: OncePerAttack

Stats functor context: `OnStatusApply`

## Condition: Heat

**[Heat](https://bg3.wiki/wiki/Heat)**

Duration: 2 turns

- Engulfed by a vengeful fire. Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage each turn, but can use [Heat Convergence](https://bg3.wiki/wiki/Heat_Convergence).
- **Heat Convergence** consumes all remaining turns of **Heat** to deal extra [Fire](https://bg3.wiki/wiki/Fire) damage on their next fire spell or attack.
- **Heat** has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Cinder Shoes](https://bg3.wiki/wiki/Cinder_Shoes)

## Notes

- Applying [Burn](https://bg3.wiki/wiki/Burning) to multiple enemies with a single action (such as throwing [Alchemist's Fire](https://bg3.wiki/wiki/Alchemist%27s_Fire) at a group of enemies) only grants 2 turns of [Heat](https://bg3.wiki/wiki/Heat).
