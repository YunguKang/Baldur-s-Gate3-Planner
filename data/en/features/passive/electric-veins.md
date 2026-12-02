---
id: electric-veins
title_en: Electric Veins
section: features/passive
source_url: https://bg3.wiki/wiki/Electric_Veins
source_revision: 432478
source_lastmod: '2026-11-28T13:23:51Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Passive features
uids:
- MAG_ChargedLightning_Charge_OnSpellDamage_Passive
properties:
  _: 'Recharge: Per attack'
---

# Electric Veins

**Electric Veins** is a passive feature that grants you a bonus when you deal damage with a spell or cantrip.

## Description

When the wielder deals damage with a spell or cantrip, they gain 2 [Lightning Charges](../../conditions/lightning-charges.md).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_ChargedLightning_Charge_OnSpellDamage_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Lightning Charges

**[Lightning Charges](../../conditions/lightning-charges.md)**

Duration: 2 turns

- Lightning courses through you. You have +1 to [Attack Rolls](../../core-rules/attacks.md) and deal an additional 1 [Lightning](../../core-rules/damage-types/lightning.md) damage.
- If you gain 5 charges, they are consumed the next time you deal damage, and you deal an additional 1d8 [Lightning](../../core-rules/damage-types/lightning.md)[DRS](../../core-rules/damage-mechanics.md) damage.
- You lose 1 charge per turn.

## How to learn

Granted by the weapons:

- [The Spellsparkler](../../equipment/weapons/the-spellsparkler.md)

## Notes

- The Electric Veins feature applies *once* per attack, meaning multi-hit spells like [Magic Missile](../../spells/level-1/magic-missile.md), [Scorching Ray](../../spells/level-2/scorching-ray.md), and [Eldritch Blast](../../spells/level-0/eldritch-blast.md) will generate Lightning Charges for each hit. Spells which hit multiple targets at one time will not generate multiple charges.
