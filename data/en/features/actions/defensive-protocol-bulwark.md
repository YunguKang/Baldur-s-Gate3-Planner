---
id: defensive-protocol-bulwark
title_en: 'Defensive Protocol: Bulwark'
section: features/actions
source_url: https://bg3.wiki/wiki/Defensive_Protocol:_Bulwark
source_revision: 287331
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-03'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
uids:
- Shout_SteelWatcher_Quadruped_ActivateBulwarkMode
- Shout_SteelWatcher_Quadruped_ActivateBulwarkMode2
properties:
  Details: 'Recharge: Twice per battle'
---

# Defensive Protocol: Bulwark

**Defensive Protocol: Bulwark** is a free action used by the [Steel Watcher Titan](../../creatures/steel-watcher-titan.md) in response to taking significant damage. The Titan enters a stationary, defensive state where it can unleash a devastating barrage of [Hellfire Missiles](hellfire-missiles.md).

## Description

Hunker down into an [Unyielding](../../conditions/unyielding-construct.md) state and [Repair](../../conditions/repair-matrix.md) yourself. While hunkered, you can launch [Hellfire Missiles](hellfire-missiles.md) and [Repel](repelling-protocol.md) combatants.

## Properties

- **Details**: Recharge: Twice per battle

## Technical details

UIDs

`Shout_SteelWatcher_Quadruped_ActivateBulwarkMode`

First use unlocked when below 75% HP

`Shout_SteelWatcher_Quadruped_ActivateBulwarkMode2`

Second use unlocked when below 50% HP

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Grants:

- [Hellfire Missiles](hellfire-missiles.md)
- [Repelling Protocol](repelling-protocol.md)

## Condition: Defensive Protocol: Bulwark

**[Defensive Protocol: Bulwark](../../conditions/defensive-protocol-bulwark-condition.md)**

Duration: 2 turns

- While in this defensive state, the Steel Watcher becomes [Unyielding](../../conditions/unyielding-construct.md) and can use its [Repair Matrix](../../conditions/repair-matrix.md), [Hellfire Missiles](hellfire-missiles.md) and [Repelling Protocol](repelling-protocol.md).
- Also grants 75 [temporary hit points](../../core-rules/hit-points.md).
- If the Steel Watcher loses these temporary hit points, he automatically uses [Terminate Bulwark Protocol](terminate-bulwark-protocol.md) and loses this condition.
- If hit by a [Flashblinder](../../items/consumables/flashblinder.md), the Steel Watcher loses this condition.

## Condition: Unyielding Construct

**[Unyielding Construct](../../conditions/unyielding-construct.md)**

Duration: 2 turns

- Only an attack dealing at least 15 damage can harm this Steel Watcher.

## Condition: Repair Matrix

**[Repair Matrix](../../conditions/repair-matrix.md)**

Duration: 2 turns

- At the start of its turn, restorative servos heal this Steel Watcher for 3d8 [Hit Points](../../core-rules/hit-points.md).

## How to learn

Used by creatures: [Steel Watcher Titan](../../creatures/steel-watcher-titan.md)

## Notes

- In total, while in this state, the Steel Watcher Titan has the following effects:
  - Gains 75 [temporary hit points](../../core-rules/hit-points.md), increased to 200 [temporary hit points](../../core-rules/hit-points.md) on [Honour](../../core-rules/difficulty.md) mode.
  - Heals 3d8 [Hit Points](../../core-rules/hit-points.md) per round, increased to 6d8+14 [Hit Points](../../core-rules/hit-points.md) on Honour mode.
  - Ignores any damage less than 15 points, with the threshold increased to 40 on Honour mode. Note that this does not reduce the damage of an attack that exceeds the threshold.
  - Becomes immobile.
  - Gains access to [Hellfire Missiles](hellfire-missiles.md) and [Repel](repelling-protocol.md).
  - Loses access to all its other actions such as [Multiattack](multiattack-steel-watcher-titan.md), [Launch Protocol: Bola](launch-protocol-bola.md), and [Hellfire Curse](../../spells/level-1/hellfire-curse.md).
- This action technically has a once per combat limit but the Steel Watcher Titan is given two identical copies of it. As a result, it can can use this action twice per combat.
- The Steel Watcher Titan unlocks this action after dropping to certain [hit points](../../core-rules/hit-points.md) thresholds. Once it is below 75% HP, it can use the first copy of the ability. It unlocks the second use after dropping to 50% HP.
