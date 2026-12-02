---
id: fiery-return
title_en: Fiery Return
section: features/passive
source_url: https://bg3.wiki/wiki/Fiery_Return
source_revision: 432561
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Fire_BonusActionOnFireSpell_Passive
properties:
  _: 'Recharge: Per attack'
---

# Fiery Return

**Fiery Return** is a passive feature that grants extra bonus actions when you deal fire damage with a leveled spell.

## Description

When you deal [Fire](https://bg3.wiki/wiki/Fire) damage with a levelled spell, you [Burn](https://bg3.wiki/wiki/Burning) yourself and gain an additional [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) this round.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_BonusActionOnFireSpell_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Extra Bonus Action

**[Extra Bonus Action](https://bg3.wiki/wiki/Extra_Bonus_Action)**

Duration: 1 turn

- Grants an additional [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) on this turn.

## Condition: Burning

**[Burning](https://bg3.wiki/wiki/Burning)**

Duration: 2 turns

- Takes 1d4 [Fire](https://bg3.wiki/wiki/Fire) damage per turn.

## How to learn

Granted by the equipment:

- [Circlet of Fire](https://bg3.wiki/wiki/Circlet_of_Fire) *(legacy)*
- [Pyroquickness Hat](https://bg3.wiki/wiki/Pyroquickness_Hat)

## Notes

- The conditions for activating Fiery Return are to deal fire damage with a non-cantrip spell *or* a melee spell attack roll.
  - Attacks with a [Flame Blade](https://bg3.wiki/wiki/Flame_Blade) conjured by the druid spell count as melee spell attacks, so they trigger Fiery Return. However, this is not true of a Flame Blade summoned by a [mephistopheles tiefling's](https://bg3.wiki/wiki/Mephistopheles_tiefling) racial feature or a permanent Flame Blade acquired through the exploit described [here](https://bg3.wiki/wiki/Flame_Blade#Bugs).
  - The [Daredevil Gloves](https://bg3.wiki/wiki/Daredevil_Gloves) can turn ranged spell attacks into melee spell attacks, so cantrips like [Fire Bolt](https://bg3.wiki/wiki/Fire_Bolt) *can* trigger Fiery Return when paired with the gloves.

## Bugs

- If Fiery Return is triggered with a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) (for example, with [Metamagic: Quickened Spell](https://bg3.wiki/wiki/Metamagic:_Quickened_Spell)), the extra bonus action granted by this passive is wasted and consumed immediately.
- [Hellcrawler](https://bg3.wiki/wiki/Hellcrawler), a class action granted by the [Helldusk Boots](https://bg3.wiki/wiki/Helldusk_Boots), triggers Fiery Return, essentially negating the bonus action cost.
- [Searing Smite](https://bg3.wiki/wiki/Searing_Smite) does not trigger Fiery Return.
