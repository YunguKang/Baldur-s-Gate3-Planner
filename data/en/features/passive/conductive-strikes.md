---
id: conductive-strikes
title_en: Conductive Strikes
section: features/passive
source_url: https://bg3.wiki/wiki/Conductive_Strikes
source_revision: 432187
source_lastmod: '2026-11-28T13:25:12Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_ChargedLightning_Charge_OnUnarmedDamage_Passive
---

# Conductive Strikes

**Conductive Strikes** is a passive feature that adds lightning charges when performing an unarmed attack.

## Description

On a hit with an unarmed attack, the wearer gains 2 [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges).

## Technical details

UID

`MAG_ChargedLightning_Charge_OnUnarmedDamage_Passive`

Stats functor context: `OnDamage`

## Condition: Lightning Charges

**[Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges)**

Duration: 2 turns

- Lightning courses through you. You have +1 to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) and deal an additional 1 [Lightning](https://bg3.wiki/wiki/Lightning) damage.
- If you gain 5 charges, they are consumed the next time you deal damage, and you deal an additional 1d8 [Lightning](https://bg3.wiki/wiki/Lightning)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage.
- You lose 1 charge per turn.

## How to learn

Granted by the equipment:

- [The Sparkle Hands](https://bg3.wiki/wiki/The_Sparkle_Hands)

## Notes

- Conductive Strikes grants Lightning Charges on any unarmed attack, which includes [Throw](https://bg3.wiki/wiki/Throw) attacks.
- Unlike similar passives, Conductive Strikes lacks a `OncePerAttack` restriction and thus triggers on any source of damage during an attack. For example, a [Giant](https://bg3.wiki/wiki/Giant_(barbarian_subclass)) Barbarian:
  - Throwing [Lightning Jabber](https://bg3.wiki/wiki/Lightning_Jabber) deals damage from the weapon, granting 2 Lightning Charges.
  - Deals lighting damage from [Throwing: Lightning Damage](https://bg3.wiki/wiki/Throwing:_Lightning_Damage), granting an additional 2 Lightning Charges.
  - Deals damage from [Elemental Cleaver](https://bg3.wiki/wiki/Elemental_Cleaver), granting an additional 2 Lightning Charges.
    - When combined altogether, a total of 6 Lightning Charges have been granted by a single attack.
