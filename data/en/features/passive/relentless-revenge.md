---
id: relentless-revenge
title_en: Relentless Revenge
section: features/passive
source_url: https://bg3.wiki/wiki/Relentless_Revenge
source_revision: 433017
source_lastmod: '2026-11-28T13:23:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_LowHP_IncreaseDamage_Passive
---

# Relentless Revenge

**Relentless Revenge** is a passive feature that increases the wielder's damage whenever they are severely injured.

## Description

When the wielder has 50% [hit points](https://bg3.wiki/wiki/Hit_points) or less, they deal an additional 1d4 [Slashing](https://bg3.wiki/wiki/Slashing) damage.

## Technical details

UID

`MAG_LowHP_IncreaseDamage_Passive`

Stats functor context: `OnDamage`

## How to learn

Granted by the weapons:

- [Blooded Greataxe](https://bg3.wiki/wiki/Blooded_Greataxe)

## Notes

- The bonus damage applies only to attacks made with the weapon that has Relentless Revenge.

## Bugs

- In Honour mode, once the wielder has 50% [hit points](https://bg3.wiki/wiki/Hit_points) or less, the weapon tooltip incorrectly lists two entries of *+1d4 [Slashing](https://bg3.wiki/wiki/Slashing)*, with one also stating *(Conditional)*. This is merely a UI bug, and the weapon will correctly deal 1d4 [Slashing](https://bg3.wiki/wiki/Slashing) additional damage.
