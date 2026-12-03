---
id: scar-of-the-sand-eclipse
title_en: Scar of the Sand Eclipse
section: features/passive
source_url: https://bg3.wiki/wiki/Scar_of_the_Sand_Eclipse
source_revision: 433074
source_lastmod: '2026-11-28T13:22:52Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Passive features
uids:
- Scar_Eclipse_Gur
---

# Scar of the Sand Eclipse

**Scar of the Sand Eclipse** is a passive feature that grants attacks an extra 4d8 slashing damage when a creatures [Hit Points](../../core-rules/hit-points.md) are at 20% or lower.

## Description

Your attacks deal an additional 4d8 [Slashing](../../core-rules/damage-types/slashing.md) damage when your hit points are at 20% or lower.

## Technical details

UID

`Scar_Eclipse_Gur`

Property flags: Highlighted

Stats functor context: `OnDamaged`, `OnHealed`

## How to learn

Used by creatures:

- [Ulma](../../creatures/ulma.md)

## Notes

- Though not stated in the description, this feature does not activate if Ulma is disarmed prior to being reduced to 20% or lower hit points. It remains active if Ulma is disarmed while already at 20% of lower hit points until damage or healing is applied to her.

## Bugs

- Due to a coding error, the additional damage is incapable of critically hitting.
