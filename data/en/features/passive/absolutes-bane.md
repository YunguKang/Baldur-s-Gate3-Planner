---
id: absolutes-bane
title_en: Absolute's Bane
section: features/passive
source_url: https://bg3.wiki/wiki/Absolute's_Bane
source_revision: 449142
source_lastmod: '2026-11-28T13:26:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- DEN_RaidingParty_GoblinCaptain_Gloves_Passive
---

# Absolute's Bane

**Absolute's Bane** is a passive feature that penalises the user's targets with [Bane](https://bg3.wiki/wiki/Bane_(condition)) for 2 turns when you hit them with a weapon attack (melee or ranged).

## Description

On a hit with a weapon attack, possibly inflict a **-1d4** penalty to the target's [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## Technical details

UID

`DEN_RaidingParty_GoblinCaptain_Gloves_Passive`

Stats functor context: `OnDamage`

## Condition: Bane

**[Bane](https://bg3.wiki/wiki/Bane_(condition))**

Duration: 2 turns

[CHA](https://bg3.wiki/wiki/Charisma) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 11)

- Has a **-1d4** penalty to [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and [Saving Throws](https://bg3.wiki/wiki/Saving_Throw).

## How to learn

Granted by the equipment:

- [Gloves of Power](https://bg3.wiki/wiki/Gloves_of_Power)

Used by creatures:

- [Za'krug](https://bg3.wiki/wiki/Za%27krug)

## Notes

- If the wearer does not have the [Brand of the Absolute](https://bg3.wiki/wiki/Brand_of_the_Absolute), Absolute's Bane does not activate, even if it shows under *Notable Features* on a character sheet.
- The Bane effect applies on a hit from a melee or ranged weapon.
- Though not stated as such, the passive applies the [Bane](https://bg3.wiki/wiki/Bane_(condition)) condition and thus does not stack with itself or other sources of Bane, such as the [Bane](https://bg3.wiki/wiki/Bane_(spell)) spell.

## Bugs

- The Bane effect does not activate when the wearer is [disguised](https://bg3.wiki/wiki/Disguise_Self), even if it shows under *Notable Features* on a character sheet.
- The Bane effect's saving throw does not appear in the combat log, nor do reactions like [Portent Die](https://bg3.wiki/wiki/Portent_Die) trigger.
