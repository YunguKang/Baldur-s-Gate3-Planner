---
id: missile-snaring
title_en: Missile Snaring
section: features/passive
source_url: https://bg3.wiki/wiki/Missile_Snaring
source_revision: 441407
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions defined in other pages
- Passive item features
- Bugs
- Passive features
- Sources of damage reduction
uids:
- MAG_OfMissileSnaring_Gloves_Passive
- Interrupt_MAG_MissileSnaring
properties:
  Details: 'Cost: Reaction'
---

# Missile Snaring

> Not to be confused with [Deflect Missiles](deflect-missiles.md)

**Missile Snaring** is a passive feature/reaction granted by [Gloves of Missile Snaring](../../equipment/handwear/gloves-of-missile-snaring.md) which allows the wearer to spend a [Reaction](../../core-rules/resources.md) to intercept a ranged attack and reduce its damage.

It is very similar to the monk's [Deflect Missiles](deflect-missiles.md) feature except it does not allow throwing the missile back at the attacker.

## Description

You can intercept missiles from ranged weapon attacks with a [Reaction](../../core-rules/resources.md), reducing their damage by **1d10** + your [Dexterity modifier](../../core-rules/abilities.md).

You can only reduce damage from the attack - any additional effects can't be negated.

## Properties

- **Details**: Cost: [Reaction](../../core-rules/resources.md)

## Technical details

UID

`MAG_OfMissileSnaring_Gloves_Passive`

## Reaction: Missile Snaring

Missile Snaring (Reaction)

Reduce damage from a ranged weapon by 1d10 + your Dexterity [Modifier](../../core-rules/abilities.md).

- Targets: Self
- Ask
- UID `Interrupt_MAG_MissileSnaring`

## How to learn

Granted by the equipment:

- [Gloves of Missile Snaring](../../equipment/handwear/gloves-of-missile-snaring.md)

## Notes

- You can only reduce damage from the attack - any additional effects can't be negated.
- However, if the attack does multiple types of damage (for example an [Arrow of Fire](../../items/consumables/arrow-of-fire.md)), the damage reduction is applied separately to *each* type.
- Cannot be used while under the effects of any condition in the [Polymorph Beast Shape](../../conditions/technical/polymorph-beast-shape-status-group.md) status group.

## Bugs

- Against ranged attacks that fire multiple projectiles, such as [Multiattack (Ranged)](../actions/multiattack-ranged.md) or dual wielded [Hand Crossbows](../../equipment/other/hand-crossbows.md), only the last attack can be intercepted to reduce its damage.
