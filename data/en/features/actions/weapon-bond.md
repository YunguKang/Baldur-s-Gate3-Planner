---
id: weapon-bond
title_en: Weapon Bond
section: features/actions
source_url: https://bg3.wiki/wiki/Weapon_Bond
source_revision: 424807
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
uids:
- Shout_WeaponBond
properties:
  Cost: Action
  Details: 'Range: Self'
---

# Weapon Bond

**Weapon Bond** is an [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) class action. This prevents the Fighter's main hand weapon from being disarmed and makes it automatically return to the Fighter when thrown.

## Description

Ritually bind the weapon in your main hand. The weapon can't be knocked out of your hand, and it automatically returns to you when [thrown](throw.md).

## Properties

- **Cost**: [Action](../../core-rules/resources.md)
- **Details**: Range: Self

## Technical details

UID

`Shout_WeaponBond`

## Condition: Bound Weapon

**[Bound Weapon](../../conditions/bound-weapon.md)**

Duration: Until [long rest](../../core-rules/resting.md)

- Ritually bound to its wielder.
- The weapon cannot be knocked out of the wielder's hand, and automatically returns to its wielder when [thrown](throw.md).

## How to learn

Classes:

- Class level 3: [Eldritch Knight](../../classes/subclasses/eldritch-knight.md)

## Notes

- This applies only to the weapon held in the caster's main hand.
- Only one weapon can be bound at a time. Attempting to bind another weapon causes the previous to be unbound.
- Works only with melee weapons.
- This effect is well-suited to thrown weapons given to characters who utilize the [Tavern Brawler](../passive/tavern-brawler.md) feat.
- Know that binding a weapon does *not* grant it the [Thrown](../../equipment/weapon-properties/thrown.md) property if it does not already have it. Only weapons with the Thrown property do their full weapon damage, including any added elemental effects (such as from the [Flawed Helldusk Gloves](../../equipment/handwear/flawed-helldusk-gloves.md)); otherwise they only do basic damage of an Improvised Weapon based purely on their weight.

## Bugs

- Bound weapons thrown outside of combat [do not return](../../equipment/weapon-properties/thrown.md) to their owner's hands.
- The [Bound Weapon](../../conditions/bound-weapon.md) condition lacks the `Attributed(InventoryBound)` code that is otherwise found on [Bind Pact Weapon](bind-pact-weapon.md) and [Bind Hexed Weapon](bind-hexed-weapon.md). Although this was (apparently) done to allow a bound weapon to be [Thrown](../../equipment/weapon-properties/thrown.md), it also has the side effect of allowing an [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) to give their bound weapon to any other character to use to the same effect. Thus, outside of a [long rest](../../core-rules/resting.md), this condition persists even if:
  - the caster is removed from the active party
  - the caster respecs with [Withers](../../creatures/withers.md) to another class
  - the caster is dismissed back to the [Fugue Plane](https://forgottenrealms.fandom.com/wiki/Fugue_Plane)

- For example: one can acquire a hireling, select the [Eldritch Knight](../../classes/subclasses/eldritch-knight.md) subclass at level 3, apply the bond to a weapon intended for another character, hand it back to them, then respec the hireling to a completely different class, remove them from the active party and / or dismiss them entirely.
