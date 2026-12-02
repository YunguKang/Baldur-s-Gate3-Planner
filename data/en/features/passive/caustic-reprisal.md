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

Whenever a creature deals melee damage to the wearer, that creature takes 1d4 [Acid](../../core-rules/damage-types/acid.md)[DRS](../../core-rules/damage-mechanics.md) Damage.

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

- [Fleshmelter Cloak](../../equipment/cloaks/fleshmelter-cloak.md)

## Notes

- Due to the way the game handles damage calculations, if the attacker lands a critical hit, Caustic Reprisal damage is doubled from 1d4 to 2d4.
- Caustic Reprisal only activates if the wearer takes damage. For example, when damage is reduced to 0 by [Arcane Ward](arcane-ward.md), Caustic Reprisal does not activate.
- Acid damage from Caustic Reprisal does not activate the [Ichorous Corrosion](https://bg3.wiki/wiki/Ichorous_Corrosion) passive on the [Ichorous Gloves](https://bg3.wiki/wiki/Ichorous_Gloves).

## Bugs

- If a creature protected by Caustic Reprisal (i.e., the *target* of an attack) has the [Brutal Critical](brutal-critical.md) passive or the [Savage Attacks](savage-attacks.md) passive, and the *attacker* lands a critical hit, then another 1d4 is added to the damage dealt back to the attacker, for each of these passives. For example, if a party member is a [half-orc](../../races/half-orc.md) and a [barbarian](../../classes/barbarian.md) with both of these passives, then the total damage dealt back to the attacker becomes 4d4 [Acid](../../core-rules/damage-types/acid.md) on a critical hit.[*verify*]
