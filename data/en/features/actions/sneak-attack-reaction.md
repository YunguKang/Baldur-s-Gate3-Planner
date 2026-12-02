---
id: sneak-attack-reaction
title_en: Sneak Attack (reaction)
section: features/actions
source_url: https://bg3.wiki/wiki/Sneak_Attack_(reaction)
source_revision: 428535
source_lastmod: '2026-11-26T05:09:55Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
uids:
- Interrupt_SneakAttack
- SneakAttack
---

# Sneak Attack (reaction)

> This article is about the reaction to trigger Sneak Attack. For the critical hit version, see [Sneak Attack (Critical Hit)](https://bg3.wiki/wiki/Sneak_Attack_(Critical_Hit)).

**Sneak Attack** is a [rogue](https://bg3.wiki/wiki/Rogue) reaction. This ability allows the rogue to exploit an enemy's distraction and deal extra damage to their vulnerable spots with melee weapons.

The weapon must have the [finesse](https://bg3.wiki/wiki/Finesse) property, but can still utilise Strength if it is higher than Dexterity.

## Description

Deal extra damage to a foe you have [Advantage](https://bg3.wiki/wiki/Advantage) against.

You can also Sneak Attack targets [Threatened](https://bg3.wiki/wiki/Threatened) by adjacent allies provided you aren't attacking with [Disadvantage](https://bg3.wiki/wiki/Disadvantage).

## Properties

Damage: 1~61d6 [Weapon](https://bg3.wiki/wiki/Weapon)

## At higher levels

For every 2 [rogue](https://bg3.wiki/wiki/Rogue) levels above 1, your Sneak Attack deals an additional 1d6 [Weapon](https://bg3.wiki/wiki/Weapon) damage, up to 6d6 at level 11:

- 2d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 3
- 3d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 5
- 4d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 7
- 5d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 9
- 6d6 [Weapon](https://bg3.wiki/wiki/Weapon) at level 11

## Technical details

UID

`Interrupt_SneakAttack`

Interrupt Contexts

`OnCastHit`

Enable Contexts

`OnActionResourcesChanged`, `OnEquip`

Stack

`SneakAttack`

## How to learn

Other ways to learn:

- Gained by learning [Sneak Attack (Melee)](https://bg3.wiki/wiki/Sneak_Attack_(Melee)).

## Notes

- See [Sneak Attack (Melee)](https://bg3.wiki/wiki/Sneak_Attack_(Melee)) for additional information.
- Sneak Attack (reaction) is explicitly coded to include throwing attacks (via [Throw](https://bg3.wiki/wiki/Throw), [Enraged Throw](https://bg3.wiki/wiki/Enraged_Throw), and similar actions). The damage type will be the same as the equipped ranged weapon in the main hand (usually [Piercing](https://bg3.wiki/wiki/Piercing)). Sneak attack from Throw does not trigger if there is no ranged weapon equipped.
