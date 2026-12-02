---
id: polearm-master-bonus-attack
title_en: 'Polearm Master: Bonus Attack'
section: features/passive
source_url: https://bg3.wiki/wiki/Polearm_Master:_Bonus_Attack
source_revision: 433634
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- PolearmMaster_BonusAttack
properties:
  _: 'Recharge: Per turn'
---

# Polearm Master: Bonus Attack

**Polearm Master: Bonus Attack** is a [passive feature](https://bg3.wiki/wiki/Passive_feature) granted by the [Polearm Master](https://bg3.wiki/wiki/Polearm_Master) feat. It grants the ability to make an additional weaker attack with a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) after making a melee attack with a polearm.

## Description

When attacking with a [Glaive](https://bg3.wiki/wiki/Glaives), [Halberd](https://bg3.wiki/wiki/Halberds), [Pike](https://bg3.wiki/wiki/Pikes),*[See: Bugs]* [Quarterstaff](https://bg3.wiki/wiki/Quarterstaves), or [Spear](https://bg3.wiki/wiki/Spears), you can use a [Bonus Action](https://bg3.wiki/wiki/Resources#Bonus_Action) to attack with the butt of your weapon.

This attack does

1d4 (1~4) + [Strength or Dexterity modifier](https://bg3.wiki/wiki/Damage_Roll#Modifiers) [Bludgeoning](https://bg3.wiki/wiki/Bludgeoning)

## Properties

- **Details**

- Recharge: Per turn

## Technical details

UID

`PolearmMaster_BonusAttack`

Property flags: OncePerTurn

Stats functor context: `OnAttack`

## Grants:

- [Polearm Clout](https://bg3.wiki/wiki/Polearm_Clout)

## How to learn

Granted by the feats: [Polearm Master](https://bg3.wiki/wiki/Polearm_Master)

## Notes

- The damage modifier of this attack uses [Strength](https://bg3.wiki/wiki/Strength) or [Dexterity](https://bg3.wiki/wiki/Dexterity), whichever is higher, even if the weapon does not have the [finesse](https://bg3.wiki/wiki/Finesse) property, or Charisma in the case of [Pact of the Blade](https://bg3.wiki/wiki/Pact_of_the_Blade)/ [Bind Hexed Weapon](https://bg3.wiki/wiki/Bind_Hexed_Weapon). It does not change to spellcasting modifier in the case of [Shillelagh](https://bg3.wiki/wiki/Shillelagh).
- Whether an attack triggers [Polearm Clout](https://bg3.wiki/wiki/Polearm_Clout) is subject to the following conditions:
  - It only triggers once per turn. Therefore, a [Thief](https://bg3.wiki/wiki/Thief) who gains [Extra Attack](https://bg3.wiki/wiki/Extra_Attack) through multiclassing cannot twice benefit from *Polearm Master: Bonus Attack*, even though they have two bonus actions. This behaviour is different from that of [Martial Arts: Bonus Unarmed Strike](https://bg3.wiki/wiki/Martial_Arts:_Bonus_Unarmed_Strike), which can be used twice (e.g., by attacking with an action, making a bonus action attack, then making the attack granted by Extra Attack, then making a second bonus action attack.)
  - It only triggers if the *target* is in turn-based mode. As such, it will not trigger on the opening attack that would initialize combat.
  - It only triggers upon a melee weapon attack. Throw attacks made with polearms do not trigger Polearm Clout.
- This passive is not listed on character sheets.

## Bugs

- The description omits that Polearm Mastery works with [Pikes](https://bg3.wiki/wiki/Pikes) too. Polearm Master is coded to work with any weapon that is tagged as a SPEAR or STAVE (quarterstaffs), and weapons with [Extra Reach](https://bg3.wiki/wiki/Extra_Reach) (Glaives, Halberds and **Pikes**)
