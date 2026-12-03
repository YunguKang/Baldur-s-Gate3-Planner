---
id: sneak-attack-critical-hit
title_en: Sneak Attack (Critical Hit)
section: features/actions
source_url: https://bg3.wiki/wiki/Sneak_Attack_(Critical_Hit)
source_revision: 423342
source_lastmod: '2026-11-26T05:09:55Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_SneakAttack_Critical
- SneakAttack
---

# Sneak Attack (Critical Hit)

> This article is about the reaction to trigger Sneak Attack on a critical hit. For the non-critical hit version, see [Sneak Attack (reaction)](sneak-attack-reaction.md).

**Sneak Attack (Critical Hit)** is a [rogue](../../classes/rogue.md) reaction. This ability allows the rogue to exploit an enemy's distraction and deal extra damage to their vulnerable spots with melee weapons.

The weapon must have the [finesse](../../equipment/weapon-properties/finesse.md) property, but can still utilise Strength if it is higher than Dexterity.

## Description

Deal extra damage to a foe you have [Advantage](../../core-rules/advantage.md) against.

You can also Sneak Attack targets [Threatened](../../conditions/threatened.md) by adjacent allies provided you aren't attacking with [Disadvantage](../../core-rules/advantage.md).

## Properties

Damage: 2~122d6 [Weapon](../../equipment/weapons/weapons.md)

## At higher levels

For every 2 [rogue](../../classes/rogue.md) levels above 1, your Sneak Attack deals an additional 1d6 [Weapon](../../equipment/weapons/weapons.md) damage, up to 6d6 at level 11:

- 4d6 [Weapon](../../equipment/weapons/weapons.md) at level 3
- 6d6 [Weapon](../../equipment/weapons/weapons.md) at level 5
- 8d6 [Weapon](../../equipment/weapons/weapons.md) at level 7
- 10d6 [Weapon](../../equipment/weapons/weapons.md) at level 9
- 12d6 [Weapon](../../equipment/weapons/weapons.md) at level 11

## Technical details

UID

`Interrupt_SneakAttack_Critical`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnActionResourcesChanged`, `OnEquip`

Stack

`SneakAttack`

## How to learn

Other ways to learn:

- Gained by learning [Sneak Attack (Melee)](sneak-attack-melee.md).

## Notes

- See [Sneak Attack (Melee)](sneak-attack-melee.md) for additional information.
- In-game, the damage numbers do not reflect the doubled damage dice from a critical hit. They are reflected here.
