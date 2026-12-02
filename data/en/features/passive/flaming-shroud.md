---
id: flaming-shroud
title_en: Flaming Shroud
section: features/passive
source_url: https://bg3.wiki/wiki/Flaming_Shroud
source_revision: 432568
source_lastmod: '2026-11-28T13:26:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Fire_BurningOnDamaged_Cloak_Passive
properties:
  _: 'Recharge: Per attack'
---

# Flaming Shroud

**Flaming Shroud** is a passive feature that burns enemies that damage the wearer.

## Description

A creature that damages the wearer within 2 m (7 ft) receives [Burning](https://bg3.wiki/wiki/Burning).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_BurningOnDamaged_Cloak_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamaged`

## Condition: Burning

**[Burning](https://bg3.wiki/wiki/Burning)**

Duration: 2 turns

[DEX](https://bg3.wiki/wiki/Dexterity) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 12)

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Granted by the equipment:

- [Cindermoth Cloak](https://bg3.wiki/wiki/Cindermoth_Cloak)

Used by creatures:

- [Aelis Siryasius](https://bg3.wiki/wiki/Aelis_Siryasius)

## Bugs

- Despite the tooltip stating that an attacker receives [Burning](https://bg3.wiki/wiki/Burning) upon damaging the wearer, **Flaming Shroud** requires failing a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 12 [Dexterity](https://bg3.wiki/wiki/Dexterity) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) before Burning is applied.
  - The required saving throw is attributed to the *wearer* of the cloak, rather than the attacker, making successful application at higher levels less likely.
  - Though **Flaming Shroud** states an attacker must be within 2 m (7 ft), it only triggers on a melee attack.

## Brief preview

Creatures that damage you within 2m (7ft) receive Burning.
