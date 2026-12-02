---
id: the-water-caller
title_en: The Water Caller
section: features/passive
source_url: https://bg3.wiki/wiki/The_Water_Caller
source_revision: 433342
source_lastmod: '2026-11-28T13:24:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_LC_Wave_Trident_Passive
---

# The Water Caller

**The Water Caller** is a passive feature that produces water on hit with this weapon, soaking the target.

## Description

On a hit, inflict [Wet](../../conditions/wet.md) and create a 2 m (7 ft) [Water](../../core-rules/surfaces/water-surface.md) surface centred around the target.

## Technical details

UID

`MAG_LC_Wave_Trident_Passive`

Stats functor context: `OnDamage`

## Condition: Wet

**[Wet](../../conditions/wet.md)**

Duration: 3 turns

- [Immune](../../core-rules/resistances.md) to [Burning](../../conditions/burning.md) and [Wild Magic: Burning](https://bg3.wiki/wiki/Wild_Magic:_Burning_(condition)).
- [Resistant](../../core-rules/resistances.md) to [Fire](../../core-rules/damage-types/fire.md) damage.
- [Vulnerable](../../core-rules/resistances.md) to [Lightning](../../core-rules/damage-types/lightning.md) and [Cold](../../core-rules/damage-types/cold.md) damage.

## Area: Water

**[Water](../../core-rules/surfaces/water-surface.md)**Duration: PermanentAoE: 2 m (7 ft) Radius Douses unprotected flames. Can be electrified or frozen. Type: [Surface](../../core-rules/areas.md)

## How to learn

Granted by the weapons:

- [Trident of the Waves](../../equipment/weapons/trident-of-the-waves.md)
