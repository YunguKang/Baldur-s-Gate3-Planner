---
id: nimble-attack
title_en: Nimble Attack
section: features/passive
source_url: https://bg3.wiki/wiki/Nimble_Attack
source_revision: 432922
source_lastmod: '2026-11-28T13:23:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_Mobility_MomentumOnDamage_Passive
---

# Nimble Attack

**Nimble Attack** is a passive feature that increases the movement speed of the user after hitting a target.

## Description

When the wielder hits an enemy with this weapon, they gain [Momentum](../../conditions/momentum.md) for 2 turns.

## Technical details

UID

`MAG_Mobility_MomentumOnDamage_Passive`

Stats functor context: `OnDamage`

## Condition: Momentum

**[Momentum](../../conditions/momentum.md)**

Duration: 2 turns

- Spurred on by a sense of urgency. [Movement Speed](../../core-rules/resources.md) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](../../conditions/restrained.md), [Incapacitated](../../conditions/technical/incapacitated-status-group.md), [Prone](../../conditions/technical/prone-status-group.md), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## How to learn

Granted by the weapons:

- [Speedy Reply](../../equipment/weapons/speedy-reply.md)

## Bugs

- Momentum applies multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](../../spells/level-0/booming-blade.md) and the various [Smite](../../spells/other/smite.md) spells.
