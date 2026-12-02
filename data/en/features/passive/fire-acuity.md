---
id: fire-acuity
title_en: Fire Acuity
section: features/passive
source_url: https://bg3.wiki/wiki/Fire_Acuity
source_revision: 432562
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Fire_ArcaneAcuityOnFireDamage_Hat_Passive
properties:
  _: 'Recharge: Per attack'
---

# Fire Acuity

**Fire Acuity** is a passive feature that increases your spell power after dealing fire damage.

## Description

Whenever you deal [Fire](https://bg3.wiki/wiki/Fire) damage, you gain [Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity) for 2 turns.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_ArcaneAcuityOnFireDamage_Hat_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Arcane Acuity

**[Arcane Acuity](https://bg3.wiki/wiki/Arcane_Acuity)**

Duration: 2 turns

- Affected entity has a +1 bonus to its spell [Attack Rolls](https://bg3.wiki/wiki/Attack_Roll) and spell [Difficulty Class](https://bg3.wiki/wiki/Spell_save_DC) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## How to learn

Granted by the equipment:

- [Hat of Fire Acuity](https://bg3.wiki/wiki/Hat_of_Fire_Acuity)

## Bugs

- Fire Acuity only functions once per attack, despite the in-game tooltip stating "whenever" you deal fire damage. It does however work for every ray of [Scorching Ray](https://bg3.wiki/wiki/Scorching_Ray), since each ray makes a separate attack roll.
