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

**Polearm Master: Bonus Attack** is a [passive feature](../../core-rules/passive-feature.md) granted by the [Polearm Master](../../feats/feats.md) feat. It grants the ability to make an additional weaker attack with a [Bonus Action](../../core-rules/resources.md) after making a melee attack with a polearm.

## Description

When attacking with a [Glaive](../../equipment/other/glaives.md), [Halberd](../../equipment/other/halberds.md), [Pike](../../equipment/other/pikes.md),*[See: Bugs]* [Quarterstaff](../../equipment/other/quarterstaves.md), or [Spear](../../equipment/other/spears.md), you can use a [Bonus Action](../../core-rules/resources.md) to attack with the butt of your weapon.

This attack does

1d4 (1~4) + [Strength or Dexterity modifier](../../core-rules/damage.md) [Bludgeoning](../../core-rules/damage-types/bludgeoning.md)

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

Granted by the feats: [Polearm Master](../../feats/feats.md)

## Notes

- The damage modifier of this attack uses [Strength](../../core-rules/abilities/strength.md) or [Dexterity](../../core-rules/abilities/dexterity.md), whichever is higher, even if the weapon does not have the [finesse](../../equipment/weapon-properties/finesse.md) property, or Charisma in the case of [Pact of the Blade](../actions/pact-of-the-blade.md)/ [Bind Hexed Weapon](../actions/bind-hexed-weapon.md). It does not change to spellcasting modifier in the case of [Shillelagh](../../spells/level-0/shillelagh.md).
- Whether an attack triggers [Polearm Clout](https://bg3.wiki/wiki/Polearm_Clout) is subject to the following conditions:
  - It only triggers once per turn. Therefore, a [Thief](../../classes/subclasses/thief.md) who gains [Extra Attack](extra-attack.md) through multiclassing cannot twice benefit from *Polearm Master: Bonus Attack*, even though they have two bonus actions. This behaviour is different from that of [Martial Arts: Bonus Unarmed Strike](martial-arts-bonus-unarmed-strike.md), which can be used twice (e.g., by attacking with an action, making a bonus action attack, then making the attack granted by Extra Attack, then making a second bonus action attack.)
  - It only triggers if the *target* is in turn-based mode. As such, it will not trigger on the opening attack that would initialize combat.
  - It only triggers upon a melee weapon attack. Throw attacks made with polearms do not trigger Polearm Clout.
- This passive is not listed on character sheets.

## Bugs

- The description omits that Polearm Mastery works with [Pikes](../../equipment/other/pikes.md) too. Polearm Master is coded to work with any weapon that is tagged as a SPEAR or STAVE (quarterstaffs), and weapons with [Extra Reach](../../equipment/weapon-properties/extra-reach.md) (Glaives, Halberds and **Pikes**)
