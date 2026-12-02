---
id: war-priest
title_en: War Priest
section: features/passive
source_url: https://bg3.wiki/wiki/War_Priest
source_revision: 444873
source_lastmod: '2026-11-28T13:22:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passives that gain benefits at higher levels
- Class features
- Passive features
uids:
- WarPriest
properties:
  Details: 'Cost: Bonus Action + War Priest Charge'
---

# War Priest

**War Priest** is a [War Domain](../../classes/subclasses/war-domain.md) [Cleric](../../classes/cleric.md) passive feature which allows the cleric to make a limited number of bonus action attacks using War Priest Charges that recharge after a long rest.

## Description

When you make an unarmed or weapon attack, you can spend a [War Priest Charge](../other/war-priest-charge.md) to make an additional attack as a [Bonus Action](../../core-rules/resources.md).

## Properties

- **Details**: Cost: [Bonus Action](../../core-rules/resources.md) + [War Priest Charge](../other/war-priest-charge.md)

## At higher levels

A War Domain Cleric begins with three [War Priest Charges](../other/war-priest-charge.md) per long rest. This increases to:

- Four charges at Cleric Level 5
- Five charges at Cleric Level 8
- Six charges at Cleric Level 11

## Technical details

UID

`WarPriest`

Property flags: Highlighted

Stats functor context: `OnCast`, `OnStatusApplied`, `OnStatusRemoved`

## How to learn

Classes:

- Class level 1: [War Domain](../../classes/subclasses/war-domain.md)

Used by creatures:

- [Adrielle](../../creatures/adrielle.md)

## Notes

- This feature triggers in the same way as [Extra Attack](extra-attack.md): after making an attack, a cleric's attack actions are highlighted; there is no toggle or prompt for confirmation.
- [War Priest Charges](../other/war-priest-charge.md) are always used before a second action, if a bonus action is available. For example, if a character with War Priest Charges uses [Action Surge](../actions/action-surge.md), then the character first uses the attack(s) of their first action, then uses a bonus action and consumes a War Priest Charge, and then finally makes the attack(s) provided by their second action.
- This feature has been changed slightly from the version in D&D 5e, where a cleric instead had an amount of charges equal to their [Wisdom](../../core-rules/abilities/wisdom.md) modifier, with a minimum of 1 (and therefore usually had 3 to 5 charges).
