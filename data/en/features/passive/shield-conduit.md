---
id: shield-conduit
title_en: Shield Conduit
section: features/passive
source_url: https://bg3.wiki/wiki/Shield_Conduit
source_revision: 433131
source_lastmod: '2026-11-28T13:24:35Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Damage Rider As Source
- Passive item features
- Bugs
- Passive features
uids:
- MAG_ShieldConduit_Passive
---

# Shield Conduit

**Shield Conduit** is a passive feature that reduces physical damage taken.

## Description

The shield shrouds the wearer with [Force Conduit](../../conditions/force-conduit.md) at the start of its turn in combat.

## Technical details

UID

`MAG_ShieldConduit_Passive`

## Condition: Force Conduit

**[Force Conduit](../../conditions/force-conduit.md)**

Duration: 2 turns

- [Bludgeoning](../../core-rules/damage-types/bludgeoning.md), [Piercing](../../core-rules/damage-types/piercing.md), and [Slashing](../../core-rules/damage-types/slashing.md) damage against the affected entity is reduced by 1 per turn remaining.
- If the entity takes damage while it has 5 or more turns remaining, it deals 1d4 [Force](../../core-rules/damage-types/force.md)[DRS](../../core-rules/damage-mechanics.md) damage in a 6 m (20 ft) radius.
- Maximum Duration: 7 turns.

## How to learn

Granted by the equipment:

- [Swires' Sledboard](../../equipment/shields/swires-sledboard.md)

## Notes

- Shield Conduit actually applies 2 turns of Force Conduit per turn, not 1 as the tooltip implies. However, as Force Conduit loses duration at the start of each turn, it appears that only 1 turn is applied.

## Bugs

- Shield Conduit is missing code found in other Force Conduit passives that applies a visual effect on the wielder when receiving turns of Force Conduit.
