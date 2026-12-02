---
id: sanctified-weapon
title_en: Sanctified Weapon
section: features/passive
source_url: https://bg3.wiki/wiki/Sanctified_Weapon
source_revision: 433065
source_lastmod: '2026-11-28T13:24:13Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Passive features
uids:
- MAG_UndeadTurning_Weapon_Passive
---

# Sanctified Weapon

**Sanctified Weapon** is a passive feature that causes undead creatures to flee.

## Description

Undead creatures struck by this weapon are possibly [Turned](../../conditions/turned.md).

## Technical details

UID

`MAG_UndeadTurning_Weapon_Passive`

Stats functor context: `OnDamage`

## Condition: Turned

**[Turned](../../conditions/turned.md)**

Duration: 3 turns

[WIS](../../core-rules/abilities/wisdom.md) [Save](../../core-rules/saving-throws.md) ([DC](../../core-rules/dice-rolls.md) 13)

- A turned creature must spend its turns trying to move as far away from the creature which turned it as possible.
- It cannot willingly move to a space within 9 m (30 ft) of that creature.
- It also cannot take [Reactions](../../core-rules/resources.md).
- For its [Actions](../../core-rules/resources.md), it can use only the [Dash](../actions/dash.md) action or try to escape from an effect that prevents it from moving.
- **The condition ends upon taking damage.**

## How to learn

Granted by the weapons:

- [The Sacred Star](../../equipment/weapons/the-sacred-star.md)
