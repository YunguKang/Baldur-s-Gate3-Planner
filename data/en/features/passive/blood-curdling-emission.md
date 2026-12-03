---
id: blood-curdling-emission
title_en: Blood-Curdling Emission
section: features/passive
source_url: https://bg3.wiki/wiki/Blood-Curdling_Emission
source_revision: 432126
source_lastmod: '2026-11-28T13:23:33Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_BansheeBless_Passive
---

# Blood-Curdling Emission

**Blood-Curdling Emission** is a passive feature that allows the weapon to scare its target. It deals extra damage and increases chance to hit against frightened targets.

## Description

On a hit, possibly inflict [Frightened](../../conditions/frightened.md) ([DC](../../core-rules/dice-rolls.md) 12 [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throw](../../core-rules/saving-throws.md)). Gain a +1d4 bonus to attack and damage against Frightened creatures.

## Technical details

UID

`MAG_BansheeBless_Passive`

## How to learn

Granted by the weapons:

- [Bow of the Banshee](../../equipment/weapons/bow-of-the-banshee.md)

## Notes

- Blood-Curdling Emission grants different effects depending on how the wielder attacks:
  - Attacks made with the shortbow have a chance to inflict [Frightened](../../conditions/frightened.md).
  - All *weapon* attacks (not just from the shortbow itself) against Frightened creatures gain +1d4 to damage rolls.
  - All attacks (including unarmed and spell attacks) against Frightened creatures gain +1d4 to attack rolls.
- The Frightened condition is not actually applied by the passive feature, but by the [Bow of the Banshee](../../equipment/weapons/bow-of-the-banshee.md) itself.

## Bugs

- The combat log erroneously references the [spell save DC](../../core-rules/dice-rolls.md) of the wielder; it still uses the fixed DC of 12.
- This ability is not affected by effects providing advantage or disadvantage on saving throws against being [Frightened](../../conditions/frightened.md), such as [Countercharm](../actions/countercharm.md) or [Shield of the Undevout](../../equipment/shields/shield-of-the-undevout.md).
