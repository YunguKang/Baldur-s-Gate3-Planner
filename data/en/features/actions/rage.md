---
id: rage
title_en: Rage
section: features/actions
source_url: https://bg3.wiki/wiki/Rage
source_revision: 422103
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Rage actions
- Bugs
uids:
- Shout_Rage
properties:
  Cost: Bonus Action + Rage Charge
  Details:
  - 'Range: Self'
  - 'Duration: 10 turns'
---

# Rage

> This article is about the base barbarian action. For the identically named version used by Beastmaster boars, see [Rage (Boar)](https://bg3.wiki/wiki/Rage_(Boar)). For other uses, see [Rage (disambiguation)](https://bg3.wiki/wiki/Rage_(disambiguation)).

**Rage** is a [Barbarian](https://bg3.wiki/wiki/Barbarian) bonus action and class feature. Enter a Rage to gain [resistance](https://bg3.wiki/wiki/Resistance) against physical damage, deal extra melee and thrown damage, and [Advantage](https://bg3.wiki/wiki/Advantage) on Strength [checks](https://bg3.wiki/wiki/Checks) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw). Wearing [heavy armour](https://bg3.wiki/wiki/Heavy_armour) imposes the [Rage Impeded](https://bg3.wiki/wiki/Rage_Impeded) condition, removing most benefits of Rage.

## Description

Deal **2** extra damage with melee and improvised weapons, and throwing.

Gain [Resistance](https://bg3.wiki/wiki/Resistance) to physical damage, and [Advantage](https://bg3.wiki/wiki/Advantage) on Strength [Checks](https://bg3.wiki/wiki/Checks) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throws).

Available only in combat.<br>Rage ends early if you don't attack an enemy or take damage each turn.*[See: Bugs]*<br>You can't cast or concentrate on spells while raging.

## Properties

- **Cost**: [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) + [Rage Charge](https://bg3.wiki/wiki/Rage_Charge)
- **Details**
  - Range: Self
  - Duration: 10 turns

## At higher levels

At level 9, the bonus damage to attacks granted by Rage increases to **+3**.

## Technical details

UID

`Shout_Rage`

## Grants:

- [End Rage](https://bg3.wiki/wiki/End_Rage)

## Condition: Rage

**[Rage](https://bg3.wiki/wiki/Rage_(condition))**

Duration: 10 turns

- Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, unarmed strikes, and while throwing objects.
- Has [resistance](https://bg3.wiki/wiki/Resistance) to [Physical](https://bg3.wiki/wiki/Physical) damage, and [Advantage](https://bg3.wiki/wiki/Advantage) on Strength [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).
- Cannot cast or concentrate on [Spells](https://bg3.wiki/wiki/Spells).

## Condition: Rage Impeded

**[Rage Impeded](https://bg3.wiki/wiki/Rage_Impeded)**

Duration: Permanent

- Weighed down by [Heavy Armour](https://bg3.wiki/wiki/Heavy_Armour). Until the armour is removed, Raging won't grant extra damage, [resistance](https://bg3.wiki/wiki/Damage_Types#Damage_Vulnerability,_Resistance_and_Immunity) to physical damage, or [Advantage](https://bg3.wiki/wiki/Advantage) on [Strength](https://bg3.wiki/wiki/Strength) [Checks](https://bg3.wiki/wiki/Ability_Check) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Classes:

- Class level 1: [Barbarian](https://bg3.wiki/wiki/Barbarian)

## Notes

- "Attacks" to maintain Rage can be any ability targetting a non-allied creature and are not limited to standard weapon attacks. Abilities like [Shove](https://bg3.wiki/wiki/Shove) or [illithid powers](https://bg3.wiki/wiki/Illithid_powers) like [Black Hole](https://bg3.wiki/wiki/Black_Hole) also count towards maintaining Rage.
- Rage cannot be used while being [Calmed](https://bg3.wiki/wiki/Calmed).
- In a departure from D&D 5e rules, Rage bonus damage can apply to melee weapons not using [Strength](https://bg3.wiki/wiki/Strength) (e.g. [finesse](https://bg3.wiki/wiki/Finesse) weapons using [Dexterity](https://bg3.wiki/wiki/Dexterity)).
- Although not stated in the in-game tooltip, Rage bonus damage also applies to [unarmed strikes](https://bg3.wiki/wiki/Unarmed_Strike).
- Entering a rage automatically ends [concentrations](https://bg3.wiki/wiki/Concentration) from all sources but concentrations from non-spell sources can be started during rage e.g. [Blessing of the Trickster](https://bg3.wiki/wiki/Blessing_of_the_Trickster) and [Mantle of Majesty: Command](https://bg3.wiki/wiki/Mantle_of_Majesty:_Command).

## Bugs

- Taking damage will not maintain Rage if the barbarian has another passive feature which also triggers on taking damage (more precisely, any passive with an `OnDamaged` `StatsFunctorContext`). Examples include:
  - [Uncanny Dodge](https://bg3.wiki/wiki/Uncanny_Dodge)
  - [Grievous Retribution](https://bg3.wiki/wiki/Grievous_Retribution) from the [Bloodguzzler Garb](https://bg3.wiki/wiki/Bloodguzzler_Garb) and [Cloth Armour](https://bg3.wiki/wiki/Cloth_Armour)
  - [Caustic Reprisal](https://bg3.wiki/wiki/Caustic_Reprisal) from the [Fleshmelter Cloak](https://bg3.wiki/wiki/Fleshmelter_Cloak)
  - [Countershock](https://bg3.wiki/wiki/Countershock) from [The Jolty Vest](https://bg3.wiki/wiki/The_Jolty_Vest)
  - [Force Conduit](https://bg3.wiki/wiki/Force_Conduit) (even with insufficient charges to trigger an explosion)
- If the Rage animation plays while the player does not have control in turn-based mode (for example, by ending the turn with no other characters in the [active turn order](https://bg3.wiki/wiki/Turn-based_mode#Turn_order)), no Rage charges will be consumed. This applies to all other variants of Rage.
- Rage includes a hidden function which reduces fall damage by half. While this causes [Jump](https://bg3.wiki/wiki/Jump) tooltips to correctly show half-damage from falling, it stacks with the innate Bludgeoning resistance also granted by Rage and effectively quarters fall damage.
- This version of Rage is usable when already affected by Rage once the Barbarian reaches level 9.
