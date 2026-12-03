---
id: slayers-extra-attack
title_en: Slayer's Extra Attack
section: features/passive
source_url: https://bg3.wiki/wiki/Slayer's_Extra_Attack
source_revision: 433157
source_lastmod: '2026-11-28T13:26:46Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Slayer_ExtraAttack
---

# Slayer's Extra Attack

> This article is about the base version of the passive used in Slayer form. For the improved version granted at level 10, see [Slayer's Improved Extra Attack](https://bg3.wiki/wiki/Slayer%27s_Improved_Extra_Attack). For the normal class feature, see [Extra Attack](https://bg3.wiki/wiki/Extra_Attack).

**Slayer's Extra Attack** is a passive feature available to the [Slayer](https://bg3.wiki/wiki/Slayer), granting it two additional attacks.

## Description

You can make one additional attack after attacking with your main-hand weapon.

## Technical details

UID

`Slayer_ExtraAttack`

Property flags: Highlighted

Stats functor context: `OnCast`, `OnStatusApplied`, `OnStatusRemoved`

## How to learn

Used by creatures:

- [Slayer](https://bg3.wiki/wiki/Slayer)

## Notes

- Normally, [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) only works with actions which use weapon or unarmed [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll), but this version of the feature is triggered by any of the Slayer's unique abilities which consume [Actions](https://bg3.wiki/wiki/Resources#Action), even the ones that are not attacks. These are:
  - [Multiattack](https://bg3.wiki/wiki/Multiattack_(Slayer)) - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [Slay](https://bg3.wiki/wiki/Slay) - [Attack Roll](https://bg3.wiki/wiki/Attack_Roll)
  - [Let the Slaughter Begin](https://bg3.wiki/wiki/Let_the_Slaughter_Begin) - [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw)
  - [Sumptuous Blood Bath](https://bg3.wiki/wiki/Sumptuous_Blood_Bath) - [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw)
- While the non-attack roll actions trigger Slayer's Extra Attack, they *cannot* be used as the free follow up attack. In order to use them with Slayer's Extra Attack, they must be the initial action. For example, it is possible use [Sumptuous Blood Bath](https://bg3.wiki/wiki/Sumptuous_Blood_Bath) and then [Slay](https://bg3.wiki/wiki/Slay) as the free Extra Attack action, but not vice versa.
- At level 10, this passive grants two additional attacks.

## Bugs

- The in-game description for this passive is copied from [Slayer's Improved Extra Attack](https://bg3.wiki/wiki/Slayer%27s_Improved_Extra_Attack) and states that it grants two additional attacks, but it actually only grants one. It also does not require an attack with a main-hand weapon.
