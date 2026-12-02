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

Whenever you deal [Fire](../../core-rules/damage-types/fire.md) damage, you gain [Arcane Acuity](../../conditions/arcane-acuity.md) for 2 turns.

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Fire_ArcaneAcuityOnFireDamage_Hat_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Arcane Acuity

**[Arcane Acuity](../../conditions/arcane-acuity.md)**

Duration: 2 turns

- Affected entity has a +1 bonus to its spell [Attack Rolls](../../core-rules/attacks.md) and spell [Difficulty Class](../../core-rules/dice-rolls.md) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## How to learn

Granted by the equipment:

- [Hat of Fire Acuity](../../equipment/headwear/hat-of-fire-acuity.md)

## Bugs

- Fire Acuity only functions once per attack, despite the in-game tooltip stating "whenever" you deal fire damage. It does however work for every ray of [Scorching Ray](../../spells/level-2/scorching-ray.md), since each ray makes a separate attack roll.
