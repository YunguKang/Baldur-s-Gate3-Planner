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

On a hit infused with one of your [Smites](https://bg3.wiki/wiki/Divine_Smite), the target must succeed a [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) or become [Dazed](https://bg3.wiki/wiki/Dazed).

## Technical details

UID

`MAG_DazingSmite_Passive`

Stats functor context: `OnDamage`, `OnStatusApply`

## Condition: Dazed

**[Dazed](https://bg3.wiki/wiki/Dazed)**

Duration: 2 turns

[CON](https://bg3.wiki/wiki/Constitution) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Has [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on [Wisdom](https://bg3.wiki/wiki/Wisdom) [Saving Throws](https://bg3.wiki/wiki/Saving_Throw), can't take [Reactions](https://bg3.wiki/wiki/Resources#Reaction), and loses the [Dexterity](https://bg3.wiki/wiki/Dexterity) bonus to their [Armour Class](https://bg3.wiki/wiki/Armour_Class).
- Removed if an ally [Helps](https://bg3.wiki/wiki/Help) this creature.

## How to learn

Granted by the weapons:

- [Blackguard's Sword](https://bg3.wiki/wiki/Blackguard%27s_Sword)

Used by creatures:

- [That Which Guards](https://bg3.wiki/wiki/That_Which_Guards)

## Notes

- Dazing Smite will activate when used with the ranged variants of smites when attacking with a ranged weapon.
- Dazing Smite requires damage to be dealt when attacking with a smite spell, and not simply for a hit to occur.

## Bugs

- Dazing Smite will not activate when used with the following smites:
  - [Banishing Smite (Melee)](https://bg3.wiki/wiki/Banishing_Smite_(Melee)) when cast at level 6
  - [Blinding Smite](https://bg3.wiki/wiki/Blinding_Smite) when cast at level 4, 5, and 6
  - [Branding Smite (Ranged)](https://bg3.wiki/wiki/Branding_Smite_(Ranged)) when cast at level 4, 5, and 6
  - [Divine Smite (reaction)](https://bg3.wiki/wiki/Divine_Smite_(reaction)) when cast as an interrupt to a non-smite attack (including the smites mentioned in this list)
  - [Staggering Smite](https://bg3.wiki/wiki/Staggering_Smite) when cast at level 5 and 6
