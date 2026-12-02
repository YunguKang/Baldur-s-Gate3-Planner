---
id: thunderous-acuity
title_en: Thunderous Acuity
section: features/passive
source_url: https://bg3.wiki/wiki/Thunderous_Acuity
source_revision: 433354
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Thunder_ArcaneAcuityOnThunderDamage_Hat_Passive
properties:
  _: 'Recharge: Per attack'
---

# Thunderous Acuity

**Thunderous Acuity** is a passive feature that improves the wearer's spell power after dealing thunder damage.

## Description

Whenever the wearer deals [Thunder](https://bg3.wiki/wiki/Thunder) damage, they gain [Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Thunder_ArcaneAcuityOnThunderDamage_Hat_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Arcane Acuity

**[Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity)**

Duration: 2 turns

- Affected entity has a +1 bonus to its spell [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and spell [Difficulty Class](https://bg3.wiki/wiki/Spell_save_DC) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## How to learn

Granted by the equipment:

- [Hat of Storm Scion's Power](https://bg3.wiki/wiki/Hat_of_Storm_Scion%27s_Power)

## Notes

- The [Thunder](https://bg3.wiki/wiki/Thunder) damage must directly originate from the wearer, so conditions like [Singing Sword: Shrieking](https://bg3.wiki/wiki/Singing_Sword:_Shrieking) (outside of Honour mode) and [Thunder](https://bg3.wiki/wiki/Thunder) damage caused by [Reverberation](https://bg3.wiki/wiki/Reverberation) does not trigger the passive.

## Bugs

- Though not stated, Thunderous Acuity only functions once per attack and applies 2 turns of Arcane Acuity.
