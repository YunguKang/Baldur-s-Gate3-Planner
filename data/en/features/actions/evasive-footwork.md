---
id: evasive-footwork
title_en: Evasive Footwork
section: features/actions
source_url: https://bg3.wiki/wiki/Evasive_Footwork
source_revision: 444246
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Combat manoeuvres
- Bugs
uids:
- Shout_EvasiveFootwork
properties:
  Cost: Superiority Die
  Details: 'Range: Self'
---

# Evasive Footwork

**Evasive Footwork** is a [Battle Master](../../classes/subclasses/battle-master.md) combat manoeuvre usable as a free action. All enemies targeting the Battle Master suffer [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on their melee attacks for one turn.

## Description

Evade attacks; enemies receive [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on melee attacks against you.

## Properties

- **Cost**: [Superiority Die](https://bg3.wiki/wiki/Superiority_Die)
- **Details**: Range: Self

## Technical details

UID

`Shout_EvasiveFootwork`

## Condition: Evasive Footwork

**[Evasive Footwork](https://bg3.wiki/wiki/Evasive_Footwork_(condition))**

Duration: 1 turn

Enemies have [Disadvantage](https://bg3.wiki/wiki/Disadvantage) on melee attacks against the affected entity.

## How to learn

Classes:

- Class level 3: [Battle Master](../../classes/subclasses/battle-master.md)

Granted by features:

- [Evasive Footwork](https://bg3.wiki/wiki/Evasive_Footwork_(passive_feature))

## Notes

- The tabletop version is quite different, instead granting a bonus to [AC](../../core-rules/armour-class.md) equal to the roll of a Superiority Dice for as long as the user keeps moving.
- The disadvantage on melee attacks against the user is instead more similar to the Dodge action (not implemented in the game) which grants disadvantage on all attack rolls against the user and grants advantage to the user's [Dexterity](../../core-rules/abilities/dexterity.md) [saving throws](https://bg3.wiki/wiki/Saving_throw).
- Prior to patch 8, this ability only worked on melee *weapon* attacks, instead of all melee attacks.

## Bugs

- The 1 turn duration of [Evasive Footwork](https://bg3.wiki/wiki/Evasive_Footwork_(condition)) is deceptively short. The duration ticks down at the end of the Battle Master's turn and upon doing so immediately ends. Thus, aside from opportunity attacks or ripostes made during the user's active turn, Evasive Footwork ends before any enemies make their attacks.
- This action lacks a `Self()` restriction, and can provide its effect to other characters – albeit at a very close range.
