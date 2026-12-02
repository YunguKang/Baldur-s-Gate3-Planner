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

When the wielder hits an enemy with this weapon, they gain [Momentum](https://bg3.wiki/wiki/Momentum) for 2 turns.

## Technical details

UID

`MAG_Mobility_MomentumOnDamage_Passive`

Stats functor context: `OnDamage`

## Condition: Momentum

**[Momentum](https://bg3.wiki/wiki/Momentum)**

Duration: 2 turns

- Spurred on by a sense of urgency. [Movement Speed](https://bg3.wiki/wiki/Movement_Speed) increased by 1.5 m (5 ft) per remaining duration of this effect.
- Removed when [Restrained](https://bg3.wiki/wiki/Restrained_(condition)), [Incapacitated](https://bg3.wiki/wiki/Incapacitated_(status_group)), [Prone](https://bg3.wiki/wiki/Prone_(status_group)), or slowed down.
- **Momentum** has a maximum Duration: 5 turns.

## How to learn

Granted by the weapons:

- [Speedy Reply](https://bg3.wiki/wiki/Speedy_Reply)

## Bugs

- Momentum applies multiple times per attack with spells that are considered weapon attacks and include multiple `DealDamage` functions, such as [Booming Blade](https://bg3.wiki/wiki/Booming_Blade) and the various [Smite](https://bg3.wiki/wiki/Smite) spells.
