---
id: thermodynamo
title_en: Thermodynamo
section: features/passive
source_url: https://bg3.wiki/wiki/Thermodynamo
source_revision: 433343
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_Fire_HeatOnWeaponDamage_Passive
properties:
  _: 'Recharge: Per attack'
---

# Thermodynamo

**Thermodynamo** is a passive feature that grants Heat when you deal damage.

## Description

Whenever you deal damage with this weapon, you gain 2 turns of [Heat](../../conditions/heat.md).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_HeatOnWeaponDamage_Passive`

Stats functor context: `OnDamage`

## Condition: Heat

**[Heat](../../conditions/heat.md)**

Duration: 2 turns

- Engulfed by a vengeful fire. Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage each turn, but can use [Heat Convergence](https://bg3.wiki/wiki/Heat_Convergence).
- **Heat Convergence** consumes all remaining turns of **Heat** to deal extra [Fire](../../core-rules/damage-types/fire.md) damage on their next fire spell or attack.
- **Heat** has a maximum Duration: 7 turns.

## How to learn

Granted by the weapons:

- [Hellfire Greataxe](../../equipment/weapons/hellfire-greataxe.md)
- [Thermodynamo Axe](../../equipment/weapons/thermodynamo-axe.md)

## Notes

- It is not listed in-game, but Thermodynamo can only activate once per attack, even when hitting multiple targets with [Cleave](../actions/cleave.md) or similar abilities.
