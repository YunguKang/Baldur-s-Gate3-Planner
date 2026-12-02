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

**Self-Detonation Protocol** is a class action used by [Steel Watchers](https://bg3.wiki/wiki/Steel_Watcher_(creature)), including the [Steel Watcher Titan](https://bg3.wiki/wiki/Steel_Watcher_Titan). This ability starts a self destruction sequence when their hit points get too low which culminates in a [Self-Detonation](https://bg3.wiki/wiki/Self-Detonate).

For normal Steel Watchers, this is triggered automatically as a reaction when they are reduced to 30% hit points. For the Steel Watcher Titan, this action is used on its turn if it has less than 25% hit points.

## Description

As a last resort, initiate a countdown sequence that ends with [Self-Detonation](https://bg3.wiki/wiki/Self-Detonate).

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

[IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag))

## Condition: Detonation Impending!

**[Detonation Impending!](https://bg3.wiki/wiki/Detonation_Impending!)**

Duration: 1 turn

- This Steel Watcher is preparing to [Self-Detonate](https://bg3.wiki/wiki/Self-Detonate).

## How to learn

Used by creatures: [Steel Watcher (creature)](https://bg3.wiki/wiki/Steel_Watcher_(creature)) and [Hellfire Watcher](https://bg3.wiki/wiki/Hellfire_Watcher)

## Notes

- A Steel Watcher can still trigger the Self Detonation Protocol even if it has performed an [Opportunity Attack](https://bg3.wiki/wiki/Opportunity_Attack) or had its reactions impared (e.g. via [Shocking Grasp](https://bg3.wiki/wiki/Shocking_Grasp_(condition))).

## Bugs

- The tooltip states that two turns of Detonation Impending! are applied, but it is only one.
