---
id: craterous-wounds
title_en: Craterous Wounds
section: features/passive
source_url: https://bg3.wiki/wiki/Craterous_Wounds
source_revision: 432197
source_lastmod: '2026-11-28T13:25:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Critical_Force_Critical_Passive
---

# Craterous Wounds

**Craterous Wounds** is a passive feature that adds additional force damage on a critical hit.

## Description

Whenever you score a [Critical Hit](https://bg3.wiki/wiki/Critical_Hit), deal an additional 1d6 [Force](https://bg3.wiki/wiki/Force)[DRS](https://bg3.wiki/wiki/Damage_rider_as_source) damage.

## Technical details

UID

`MAG_Critical_Force_Critical_Passive`

Stats functor context: `OnDamage`

## How to learn

Granted by the equipment:

- [Craterflesh Gloves](https://bg3.wiki/wiki/Craterflesh_Gloves)

## Notes

- Craterous Wounds is one of few [DRS](https://bg3.wiki/wiki/Damage_mechanics) that still works in Honour mode.

## Bugs

- Craterous Wounds actually deals an additional 2d6 [Force](https://bg3.wiki/wiki/Force) damage, as the damage is doubled due to being a [critical hit](https://bg3.wiki/wiki/Critical_hit).
  - When damage is added to a spell or unarmed attack, it is not listed as Craterous Wounds in the combat log.
- [Throw](https://bg3.wiki/wiki/Throw) with a weapon with the [Thrown](https://bg3.wiki/wiki/Thrown) property activates Craterous Wounds an additional time.
  - [Elemental Cleaver](https://bg3.wiki/wiki/Elemental_Cleaver) or [Throwing: Lightning Damage](https://bg3.wiki/wiki/Throwing:_Lightning_Damage) activates Craterous Wounds an additional time. When combined, it results in Craterous Wounds activating three times on a critical hit Throw attack.
