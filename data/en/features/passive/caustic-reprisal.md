---
id: caustic-reprisal
title_en: Caustic Reprisal
section: features/passive
source_url: https://bg3.wiki/wiki/Caustic_Reprisal
source_revision: 445271
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Acid_AcidMeleeCounter_Cloak_Passive
properties:
  _: 'Recharge: Per attack'
---

# Caustic Reprisal

**Caustic Reprisal** is a passive feature that retaliates against an attacker that hits the wearer.

## Description

Whenever a creature deals melee damage to the wearer, that creature takes 1d4 [Acid](https://bg3.wiki/wiki/Acid)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) Damage.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Acid_AcidMeleeCounter_Cloak_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamaged`

## How to learn

Granted by the equipment:

- [Fleshmelter Cloak](https://bg3.wiki/wiki/Fleshmelter_Cloak)

## Notes

- Due to the way the game handles damage calculations, if the attacker lands a critical hit, Caustic Reprisal damage is doubled from 1d4 to 2d4.
- Caustic Reprisal only activates if the wearer takes damage. For example, when damage is reduced to 0 by [Arcane Ward](https://bg3.wiki/wiki/Arcane_Ward), Caustic Reprisal does not activate.
- Acid damage from Caustic Reprisal does not activate the [Ichorous Corrosion](https://bg3.wiki/wiki/Ichorous_Corrosion) passive on the [Ichorous Gloves](https://bg3.wiki/wiki/Ichorous_Gloves).

## Bugs

- If a creature protected by Caustic Reprisal (i.e., the *target* of an attack) has the [Brutal Critical](https://bg3.wiki/wiki/Brutal_Critical) passive or the [Savage Attacks](https://bg3.wiki/wiki/Savage_Attacks) passive, and the *attacker* lands a critical hit, then another 1d4 is added to the damage dealt back to the attacker, for each of these passives. For example, if a party member is a [half-orc](https://bg3.wiki/wiki/Half-orc) and a [barbarian](https://bg3.wiki/wiki/Barbarian) with both of these passives, then the total damage dealt back to the attacker becomes 4d4 [Acid](https://bg3.wiki/wiki/Acid) on a critical hit.[*verify*]
