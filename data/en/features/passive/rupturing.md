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

On a hit, the target becomes [Ruptured](../../conditions/ruptured.md) for 3 turns.

## Technical details

UID

`MAG_TheHunters_Dagger_Passive`

Stats functor context: `OnDamage`

## Condition: Ruptured

**[Ruptured](../../conditions/ruptured.md)**

Duration: 3 turns

- Take 1d4 [Piercing](../../core-rules/damage-types/piercing.md) for each 1 m (3 ft) movement. Each time the damage is triggered, reduce the condition duration by 1.

## How to learn

Granted by the weapons:

- [Hunter's Dagger](../../equipment/weapons/hunters-dagger.md)

## Notes

- The Ruptured condition is applied only to weapons and weapon actions with this passive feature.
- The Ruptured condition is not applied when the weapon is [Thrown](../../equipment/weapon-properties/thrown.md).
- The duration of the Ruptured condition does not stack with multiple hits. Each subsequent hit resets the duration to 3 turns.

## Bugs

- The in-game description says the target has a [DC](../../core-rules/dice-rolls.md) 13 [Constitution](../../core-rules/abilities/constitution.md) [Saving Throw](../../core-rules/saving-throws.md) to avoid the Ruptured effect. However, this is not true and the condition is always applied.
