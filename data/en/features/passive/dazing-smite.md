---
id: dazing-smite
title_en: Dazing Smite
section: features/passive
source_url: https://bg3.wiki/wiki/Dazing_Smite
source_revision: 432240
source_lastmod: '2026-11-28T13:23:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_DazingSmite_Passive
---

# Dazing Smite

**Dazing Smite** is a passive feature that dazzles targets you hit with a Smite.

## Description

On a hit infused with one of your [Smites](../actions/divine-smite.md), the target must succeed a [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) or become [Dazed](../../conditions/dazed.md).

## Technical details

UID

`MAG_DazingSmite_Passive`

Stats functor context: `OnDamage`, `OnStatusApply`

## Condition: Dazed

**[Dazed](../../conditions/dazed.md)**

Duration: 2 turns

[CON](../../core-rules/abilities/constitution.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Has [Disadvantage](../../core-rules/advantage.md) on [Wisdom](../../core-rules/abilities/wisdom.md) [Saving Throws](../../core-rules/saving-throws.md), can't take [Reactions](../../core-rules/resources.md), and loses the [Dexterity](../../core-rules/abilities/dexterity.md) bonus to their [Armour Class](../../core-rules/armour-class.md).
- Removed if an ally [Helps](../actions/help.md) this creature.

## How to learn

Granted by the weapons:

- [Blackguard's Sword](../../equipment/weapons/blackguards-sword.md)

Used by creatures:

- [That Which Guards](https://bg3.wiki/wiki/That_Which_Guards)

## Notes

- Dazing Smite will activate when used with the ranged variants of smites when attacking with a ranged weapon.
- Dazing Smite requires damage to be dealt when attacking with a smite spell, and not simply for a hit to occur.

## Bugs

- Dazing Smite will not activate when used with the following smites:
  - [Banishing Smite (Melee)](https://bg3.wiki/wiki/Banishing_Smite_(Melee)) when cast at level 6
  - [Blinding Smite](../../spells/level-3/blinding-smite.md) when cast at level 4, 5, and 6
  - [Branding Smite (Ranged)](https://bg3.wiki/wiki/Branding_Smite_(Ranged)) when cast at level 4, 5, and 6
  - [Divine Smite (reaction)](../actions/divine-smite-reaction.md) when cast as an interrupt to a non-smite attack (including the smites mentioned in this list)
  - [Staggering Smite](../../spells/level-4/staggering-smite.md) when cast at level 5 and 6
