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

Whenever the wearer deals [Thunder](../../core-rules/damage-types/thunder.md) damage, they gain [Arcane Acuity](../../conditions/arcane-acuity.md).

## Properties

- **Details**

- Recharge: Per attack

## Technical details

UID

`MAG_Thunder_ArcaneAcuityOnThunderDamage_Hat_Passive`

Property flags: OncePerAttack

Stats functor context: `OnDamage`

## Condition: Arcane Acuity

**[Arcane Acuity](../../conditions/arcane-acuity.md)**

Duration: 2 turns

- Affected entity has a +1 bonus to its spell [Attack Rolls](../../core-rules/attacks.md) and spell [Difficulty Class](../../core-rules/dice-rolls.md) for each remaining turn.
- Reduce the duration by 2 each time the entity takes damage.

## How to learn

Granted by the equipment:

- [Hat of Storm Scion's Power](../../equipment/headwear/hat-of-storm-scions-power.md)

## Notes

- The [Thunder](../../core-rules/damage-types/thunder.md) damage must directly originate from the wearer, so conditions like [Singing Sword: Shrieking](https://bg3.wiki/wiki/Singing_Sword:_Shrieking) (outside of Honour mode) and [Thunder](../../core-rules/damage-types/thunder.md) damage caused by [Reverberation](../../conditions/reverberation.md) does not trigger the passive.

## Bugs

- Though not stated, Thunderous Acuity only functions once per attack and applies 2 turns of Arcane Acuity.
