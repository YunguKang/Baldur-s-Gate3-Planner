---
id: infectious-madness
title_en: Infectious Madness
section: features/passive
source_url: https://bg3.wiki/wiki/Infectious_Madness
source_revision: 444770
source_lastmod: '2026-11-28T13:23:08Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
uids:
- Confusion_CraniumRat
---

# Infectious Madness

**Infectious Madness** is a passive feature available to [Cranium Rats](../../creatures/cranium-rat.md), which causes attackers to become [Confused](../../conditions/confused.md) unless they pass an Intelligence [Saving Throw](../../core-rules/saving-throws.md).

## Description

After the cranium rat takes damage, the attacker must make an Intelligence Saving Throw or become Confused.

## Technical details

UID

`Confusion_CraniumRat`

Property flags: Highlighted

Stats functor context: `OnDamaged`

## Condition: confused

**[Confused](../../conditions/confused.md)**

Duration: 2 turns

[INT](../../core-rules/abilities/intelligence.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- Affected entity is [hostile](../../core-rules/hostile.md) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor

## How to learn

Used by creatures:

- [Cranium Rat](../../creatures/cranium-rat.md)

## Notes

- The combat log will show the Cranium Rats making saving throws against Infectious Madness, however the saving throws are actually being made by the attacker.
