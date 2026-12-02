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

**Rage** is a [Barbarian](../../classes/barbarian.md) bonus action and class feature. Enter a Rage to gain [resistance](../../core-rules/resistances.md) against physical damage, deal extra melee and thrown damage, and [Advantage](../../core-rules/advantage.md) on Strength [checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md). Wearing [heavy armour](../../equipment/armour/armour.md) imposes the [Rage Impeded](https://bg3.wiki/wiki/Rage_Impeded) condition, removing most benefits of Rage.

## Description

Deal **2** extra damage with melee and improvised weapons, and throwing.

Gain [Resistance](../../core-rules/resistances.md) to physical damage, and [Advantage](../../core-rules/advantage.md) on Strength [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

Available only in combat.<br>Rage ends early if you don't attack an enemy or take damage each turn.*[See: Bugs]*<br>You can't cast or concentrate on spells while raging.

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md) + [Rage Charge](../other/rage-charge.md)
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

**[Rage](../../conditions/rage-condition.md)**

Duration: 10 turns

- Deals an additional 2 (increased to 3 at level 9) damage with melee and improvised weapons, unarmed strikes, and while throwing objects.
- Has [resistance](../../core-rules/resistances.md) to [Physical](../../core-rules/damage.md) damage, and [Advantage](../../core-rules/advantage.md) on Strength [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).
- Cannot cast or concentrate on [Spells](../../spells/spells.md).

## Condition: Rage Impeded

**[Rage Impeded](https://bg3.wiki/wiki/Rage_Impeded)**

Duration: Permanent

- Weighed down by [Heavy Armour](../../equipment/armour/armour.md). Until the armour is removed, Raging won't grant extra damage, [resistance](../../core-rules/damage.md) to physical damage, or [Advantage](../../core-rules/advantage.md) on [Strength](../../core-rules/abilities/strength.md) [Checks](../../core-rules/abilities.md) and [Saving Throws](../../core-rules/saving-throws.md).

## How to learn

Classes:

- Class level 1: [Barbarian](../../classes/barbarian.md)

## Notes

- "Attacks" to maintain Rage can be any ability targetting a non-allied creature and are not limited to standard weapon attacks. Abilities like [Shove](shove.md) or [illithid powers](../illithid-powers/illithid-powers.md) like [Black Hole](../illithid-powers/black-hole.md) also count towards maintaining Rage.
- Rage cannot be used while being [Calmed](https://bg3.wiki/wiki/Calmed).
- In a departure from D&D 5e rules, Rage bonus damage can apply to melee weapons not using [Strength](../../core-rules/abilities/strength.md) (e.g. [finesse](../../equipment/weapon-properties/finesse.md) weapons using [Dexterity](../../core-rules/abilities/dexterity.md)).
- Although not stated in the in-game tooltip, Rage bonus damage also applies to [unarmed strikes](unarmed-strike.md).
- Entering a rage automatically ends [concentrations](../../core-rules/concentration.md) from all sources but concentrations from non-spell sources can be started during rage e.g. [Blessing of the Trickster](blessing-of-the-trickster.md) and [Mantle of Majesty: Command](mantle-of-majesty-command.md).

## Bugs

- Taking damage will not maintain Rage if the barbarian has another passive feature which also triggers on taking damage (more precisely, any passive with an `OnDamaged` `StatsFunctorContext`). Examples include:
  - [Uncanny Dodge](../passive/uncanny-dodge.md)
  - [Grievous Retribution](../passive/grievous-retribution.md) from the [Bloodguzzler Garb](../../equipment/armour/bloodguzzler-garb.md) and [Cloth Armour](../../equipment/armour/cloth-armour.md)
  - [Caustic Reprisal](../passive/caustic-reprisal.md) from the [Fleshmelter Cloak](../../equipment/cloaks/fleshmelter-cloak.md)
  - [Countershock](../passive/countershock.md) from [The Jolty Vest](../../equipment/armour/the-jolty-vest.md)
  - [Force Conduit](../../conditions/force-conduit.md) (even with insufficient charges to trigger an explosion)
- If the Rage animation plays while the player does not have control in turn-based mode (for example, by ending the turn with no other characters in the [active turn order](../../core-rules/turn-based-mode.md)), no Rage charges will be consumed. This applies to all other variants of Rage.
- Rage includes a hidden function which reduces fall damage by half. While this causes [Jump](jump.md) tooltips to correctly show half-damage from falling, it stacks with the innate Bludgeoning resistance also granted by Rage and effectively quarters fall damage.
- This version of Rage is usable when already affected by Rage once the Barbarian reaches level 9.
