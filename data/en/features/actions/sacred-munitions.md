---
id: sacred-munitions
title_en: Sacred Munitions
section: features/actions
source_url: https://bg3.wiki/wiki/Sacred_Munitions
source_revision: 397987
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Bonus actions
uids:
- Shout_MAG_WeaponAction_UndeadTurningBolt
properties:
  Cost: Bonus Action
  Details:
  - 'Range: Self'
  - 'Recharge: Short rest'
  - 'Duration: 1 turn'
---

# Sacred Munitions

**Sacred Munitions** is a [weapon action](https://bg3.wiki/wiki/Weapon_action) granted by [Gandrel's Aspiration](../../equipment/weapons/gandrels-aspiration.md).

## Description

Infuse your crossbow bolts with holy energy. For the rest of your turn, your ranged weapon attacks inflict [Turned](../../conditions/turned.md) against [undead](../../races/undead.md).

## Properties

- **Cost**: [Bonus Action](../../core-rules/resources.md)
- **Details**
  - Range: Self
  - Recharge: [Short rest](../../core-rules/resting.md)
  - Duration: 1 turn

## Technical details

UID

`Shout_MAG_WeaponAction_UndeadTurningBolt`

Spell flags

IsDefaultWeaponAction

## Condition: Sacred Munitions

**[Sacred Munitions](https://bg3.wiki/wiki/Sacred_Munitions_(condition))**

Duration: 1 turn

- Affected entity's ranged weapon attacks possibly inflict [Turn Undead](turn-undead.md) on a target.

## Condition: Turned

**[Turned](../../conditions/turned.md)**

Duration: 3 turns

- A turned creature must spend its turns trying to move as far away from the creature which turned it as possible.
- It cannot willingly move to a space within 9 m (30 ft) of that creature.
- It also cannot take [Reactions](../../core-rules/resources.md).
- For its [Actions](../../core-rules/resources.md), it can use only the [Dash](dash.md) action or try to escape from an effect that prevents it from moving.
- **The condition ends upon taking damage.**

## How to learn

Granted by items:

- [Gandrel's Aspiration](../../equipment/weapons/gandrels-aspiration.md)

## Notes

- The in-game description says "Your ranged weapon attacks *possibly* inflict Turn Undead," but there is actually no saving throw to resist it.
- A level 5 cleric using this feature will also have the [Destroy Undead](../passive/destroy-undead.md) feature applied to their ranged attacks, dealing 4d6 [Radiant](../../core-rules/damage-types/radiant.md) bonus damage to undead targets.
