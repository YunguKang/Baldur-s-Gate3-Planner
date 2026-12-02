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

When the wielder deals damage with a spell or cantrip, they gain 2 [Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_ChargedLightning_Charge_OnSpellDamage_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Lightning Charges

**[Lightning Charges](https://bg3.wiki/wiki/Lightning_Charges)**

Duration: 2 turns

- Lightning courses through you. You have +1 to [Attack Rolls](https://bg3.wiki/wiki/Attack_Rolls) and deal an additional 1 [Lightning](https://bg3.wiki/wiki/Lightning) damage.
- If you gain 5 charges, they are consumed the next time you deal damage, and you deal an additional 1d8 [Lightning](https://bg3.wiki/wiki/Lightning)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage.
- You lose 1 charge per turn.

## How to learn

Granted by the weapons:

- [The Spellsparkler](https://bg3.wiki/wiki/The_Spellsparkler)

## Notes

- The Electric Veins feature applies *once* per attack, meaning multi-hit spells like [Magic Missile](https://bg3.wiki/wiki/Magic_Missile), [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray), and [Eldritch Blast](https://bg3.wiki/wiki/Eldritch_Blast) will generate Lightning Charges for each hit. Spells which hit multiple targets at one time will not generate multiple charges.
