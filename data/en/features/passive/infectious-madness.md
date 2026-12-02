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

**Infectious Madness** is a passive feature available to [Cranium Rats](https://bg3.wiki/wiki/Cranium_Rat), which causes attackers to become [Confused](https://bg3.wiki/wiki/Confused) unless they pass an Intelligence [Saving Throw](https://bg3.wiki/wiki/Saving_Throw).

## Description

After the cranium rat takes damage, the attacker must make an Intelligence Saving Throw or become Confused.

## Technical details

UID

`Confusion_CraniumRat`

Property flags: Highlighted

Stats functor context: `OnDamaged`

## Condition: confused

**[Confused](https://bg3.wiki/wiki/Confused)**

Duration: 2 turns

[INT](https://bg3.wiki/wiki/Intelligence) [Save](https://bg3.wiki/wiki/Saving_throws) ([DC](https://bg3.wiki/wiki/DC) 13)

- Affected entity is [hostile](https://bg3.wiki/wiki/Hostile) to everyone, wanders around aimlessly, and occasionally skips turns in its stupor

## How to learn

Used by creatures:

- [Cranium Rat](https://bg3.wiki/wiki/Cranium_Rat)

## Notes

- The combat log will show the Cranium Rats making saving throws against Infectious Madness, however the saving throws are actually being made by the attacker.
