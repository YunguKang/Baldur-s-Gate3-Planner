---
id: self-detonation-protocol
title_en: Self-Detonation Protocol
section: features/actions
source_url: https://bg3.wiki/wiki/Self-Detonation_Protocol
source_revision: 448345
source_lastmod: '2026-11-28T13:26:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bugs
- Reactions
uids:
- Shout_SteelWatcher_Biped_SelfDestruct_Begin
- Shout_SteelWatcher_Quadruped_SelfDestruct_Begin
properties:
  Details:
  - 'Range: Self'
  - 'Recharge: Per combat'
---

# Self-Detonation Protocol

**Self-Detonation Protocol** is a class action used by [Steel Watchers](../../creatures/steel-watcher-creature.md), including the [Steel Watcher Titan](../../creatures/steel-watcher-titan.md). This ability starts a self destruction sequence when their hit points get too low which culminates in a [Self-Detonation](self-detonate.md).

For normal Steel Watchers, this is triggered automatically as a reaction when they are reduced to 30% hit points. For the Steel Watcher Titan, this action is used on its turn if it has less than 25% hit points.

## Description

As a last resort, initiate a countdown sequence that ends with [Self-Detonation](self-detonate.md).

## Properties

- **Details**
  - Range: Self
  - Recharge: Per combat

## Technical details

UIDs

`Shout_SteelWatcher_Biped_SelfDestruct_Begin`

Normal Steel Watcher version

`Shout_SteelWatcher_Quadruped_SelfDestruct_Begin`

Titan version

Spell flags

[IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## Condition: Detonation Impending!

**[Detonation Impending!](../../conditions/detonation-impending.md)**

Duration: 1 turn

- This Steel Watcher is preparing to [Self-Detonate](self-detonate.md).

## How to learn

Used by creatures: [Steel Watcher (creature)](../../creatures/steel-watcher-creature.md) and [Hellfire Watcher](../../creatures/hellfire-watcher.md)

## Notes

- A Steel Watcher can still trigger the Self Detonation Protocol even if it has performed an [Opportunity Attack](../passive/opportunity-attack.md) or had its reactions impared (e.g. via [Shocking Grasp](../../conditions/shocking-grasp-condition.md)).

## Bugs

- The tooltip states that two turns of Detonation Impending! are applied, but it is only one.
