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

Whenever you [Burn](../../conditions/burning.md) an enemy, you gain 2 turns of [Heat](../../conditions/heat.md).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_HeatOnInflictBurning_Boots_Passive`

Property flags: OncePerAttack

Stats functor context: `OnStatusApply`

## Condition: Heat

**[Heat](../../conditions/heat.md)**

Duration: 2 turns

- Engulfed by a vengeful fire. Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage each turn, but can use [Heat Convergence](https://bg3.wiki/wiki/Heat_Convergence).
- **Heat Convergence** consumes all remaining turns of **Heat** to deal extra [Fire](../../core-rules/damage-types/fire.md) damage on their next fire spell or attack.
- **Heat** has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Cinder Shoes](../../equipment/footwear/cinder-shoes.md)

## Notes

- Applying [Burn](../../conditions/burning.md) to multiple enemies with a single action (such as throwing [Alchemist's Fire](../../items/consumables/alchemists-fire.md) at a group of enemies) only grants 2 turns of [Heat](../../conditions/heat.md).
