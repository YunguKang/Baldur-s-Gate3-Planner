---
id: fervent-flames
title_en: Fervent Flames
section: features/passive
source_url: https://bg3.wiki/wiki/Fervent_Flames
source_revision: 432554
source_lastmod: '2026-11-28T13:24:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Fire_HeatOnTakingFireDamage_Amulet_Passive
properties:
  _: 'Recharge: Per turn'
---

# Fervent Flames

**Fervent Flames** is a passive feature that heats up the wearer whenever you take fire damage.

## Description

Whenever you take [Fire](../../core-rules/damage-types/fire.md) damage dealt by another creature, you gain 2 turns of [Heat](../../conditions/heat.md).

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`MAG_Fire_HeatOnTakingFireDamage_Amulet_Passive`

Property flags: OncePerTurn

Stats functor context: `OnDamaged`

## Condition: Heat

**[Heat](../../conditions/heat.md)**

Duration: 2 turns

- Engulfed by a vengeful fire. Takes 1d4 [Fire](../../core-rules/damage-types/fire.md) damage each turn, but can use [Heat Convergence](https://bg3.wiki/wiki/Heat_Convergence).
- **Heat Convergence** consumes all remaining turns of **Heat** to deal extra [Fire](../../core-rules/damage-types/fire.md) damage on their next fire spell or attack.
- **Heat** has a maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Fireheart](../../equipment/amulets/fireheart.md)

## Notes

- Damage from [Warding Bond](../../spells/level-2/warding-bond.md) will activate Fervant Flames for every damage source separately.

## Bugs

- The fire damage from the Heat condition applied by Fervent Flames will retrigger Fervent Flames, which will then add more turns of Heat.
