---
id: electric-blood
title_en: Electric Blood
section: features/passive
source_url: https://bg3.wiki/wiki/Electric_Blood
source_revision: 432477
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_ChargedLightning_Charge_OnDamage_Passive
properties:
  _: 'Recharge: Per attack'
---

# Electric Blood

**Electric Blood** is a passive feature that that adds lightning charges when dealing damage.

## Description

When the wielder deals damage using this weapon, they gain 2 [Lightning Charges](../../conditions/lightning-charges.md).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_ChargedLightning_Charge_OnDamage_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage=`

## Condition: Lightning Charges

**[Lightning Charges](../../conditions/lightning-charges.md)**

Duration: 2 turns

- Lightning courses through you. You have +1 to [Attack Rolls](../../core-rules/attacks.md) and deal an additional 1 [Lightning](../../core-rules/damage-types/lightning.md) damage.
- If you gain 5 charges, they are consumed the next time you deal damage, and you deal an additional 1d8 [Lightning](../../core-rules/damage-types/lightning.md)[DRS](../../core-rules/damage-mechanics.md) damage.
- You lose 1 charge per turn.

## How to learn

Granted by the weapons:

- [The Joltshooter](../../equipment/weapons/the-joltshooter.md)
- [The Sparky Points](../../equipment/weapons/the-sparky-points.md)

## Notes

- Electric Blood only generates Lightning Charges once per attack roll, so actions like [Slashing Flourish](../actions/slashing-flourish-ranged.md) and consumables like [Arrow of Many Targets](../../items/consumables/arrow-of-many-targets.md) will generate 2 Lightning Charges per target hit.
