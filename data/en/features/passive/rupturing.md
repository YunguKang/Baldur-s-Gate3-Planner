---
id: rupturing
title_en: Rupturing
section: features/passive
source_url: https://bg3.wiki/wiki/Rupturing
source_revision: 433063
source_lastmod: '2026-11-28T13:23:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_TheHunters_Dagger_Passive
---

# Rupturing

**Rupturing** is a passive feature that causes a target to take damage whenever they move.

## Description

On a hit, the target becomes [Ruptured](https://bg3.wiki/wiki/Ruptured) for 3 turns.

## Technical details

UID

`MAG_TheHunters_Dagger_Passive`

Stats functor context: `OnDamage`

## Condition: Ruptured

**[Ruptured](https://bg3.wiki/wiki/Ruptured)**

Duration: 3 turns

- Take 1d4 [Piercing](https://bg3.wiki/wiki/Piercing) for each 1 m (3 ft) movement. Each time the damage is triggered, reduce the condition duration by 1.

## How to learn

Granted by the weapons:

- [Hunter's Dagger](https://bg3.wiki/wiki/Hunter%27s_Dagger)

## Notes

- The Ruptured condition is applied only to weapons and weapon actions with this passive feature.
- The Ruptured condition is not applied when the weapon is [Thrown](https://bg3.wiki/wiki/Thrown).
- The duration of the Ruptured condition does not stack with multiple hits. Each subsequent hit resets the duration to 3 turns.

## Bugs

- The in-game description says the target has a [DC](https://bg3.wiki/wiki/Dice_rolls#Save_DCs) 13 [Constitution](https://bg3.wiki/wiki/Constitution) [Saving Throw](https://bg3.wiki/wiki/Saving_Throw) to avoid the Ruptured effect. However, this is not true and the condition is always applied.
